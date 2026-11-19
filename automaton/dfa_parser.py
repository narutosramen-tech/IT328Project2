"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import sys

from regex import RegularExpression

from .dfa import DFA


class DFAParser:
    """Parse comma-separated state and transition definitions into a DFA.

    Attributes:
        input_string (str): The definition with insignificant whitespace
            removed.
        dfa (DFA | None): The most recent parsing result.
    """

    input_string: str
    dfa: DFA | None

    def __init__(
            self,
            string: str
        ) -> None:
        """Store a DFA definition for parsing.

        Args:
            string (str): Comma-separated state and transition definitions.

        Raises:
            TypeError: If ``string`` is not a string.
        """
        if not isinstance(string, str):
            raise TypeError("DFA input must be a string.")

        self.input_string = "".join(string.split())
        self.dfa = None

    def parse_state_token(
            self,
            token: str
        ) -> tuple[int, bool]:
        """Parse a state token such as ``q0`` or ``q2f``.

        Args:
            token (str): A state declaration or transition endpoint.

        Raises:
            ValueError: If the token is not a valid state name.

        Returns:
            tuple[int, bool]: The numeric state name and acceptance status.
        """
        token = token.strip()

        if not token.startswith("q"):
            raise ValueError(f"Invalid state token: {token}")

        is_accepting = token.endswith("f")
        number_text = token[1:-1] if is_accepting else token[1:]

        if not number_text.isdigit():
            raise ValueError(f"Invalid state token: {token}")

        return int(number_text), is_accepting

    def parse_transition_token(
            self,
            token: str
        ) -> tuple[int, int, RegularExpression]:
        """Parse a DFA transition token.

        Args:
            token (str): A transition such as ``q0-a->q1``.

        Raises:
            ValueError: If the syntax, endpoints, or transition label is
                invalid for a DFA.

        Returns:
            tuple[int, int, RegularExpression]: The endpoints and symbol.
        """
        token = token.strip()

        if token.count("->") != 1:
            raise ValueError(f"Invalid transition token: {token}")

        left_half, end_token = token.split("->", 1)

        if left_half.count("-") != 1:
            raise ValueError(f"Invalid transition token: {token}")

        begin_token, label = left_half.split("-", 1)
        start_name, start_accepting = self.parse_state_token(begin_token)
        end_name, end_accepting = self.parse_state_token(end_token)

        if start_accepting or end_accepting:
            raise ValueError("Transition state references cannot include 'f'.")

        if label == "a":
            expression = RegularExpression.a()
        elif label == "b":
            expression = RegularExpression.b()
        elif label == "e":
            # Constructing the token is harmless; DFA.add_transition provides
            # the model-specific error that rejects epsilon transitions.
            expression = RegularExpression.epsilon()
        else:
            raise ValueError(
                "Transition label must be 'a' or 'b' on a DFA."
            )

        return start_name, end_name, expression

    def parse(
            self
        ) -> DFA:
        """Build a DFA from the stored comma-separated definition.

        States must be declared before transitions that reference them.
        State q0 is the start state and an f suffix marks acceptance.

        Raises:
            ValueError: If the definition is malformed or violates DFA
                structural rules.

        Returns:
            DFA: The parsed deterministic finite automaton.
        """
        try:
            if not self.input_string:
                raise ValueError("DFA input cannot be empty.")

            self.dfa = DFA()

            for token in self.input_string.split(","):
                if "->" not in token:
                    name, accepting = self.parse_state_token(token)
                    self.dfa.add_state(name, accepting)
                    if name == 0:
                        self.dfa.set_start_state(name)
                    continue

                start, end, expression = self.parse_transition_token(token)
                self.dfa.add_transition(start, end, expression)

            if not self.dfa.validate_complete():
                raise ValueError(
                    "The DFA must declare q0 and have exactly one outgoing "
                    "transition for both 'a' and 'b' from every state."
                )

            return self.dfa
        except (TypeError, ValueError) as error:
            print(f"DFA parse error: {error}", file=sys.stderr)
            raise

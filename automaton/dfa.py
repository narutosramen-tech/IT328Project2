"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

from .automaton import Automaton
from .transition import Transition
from regex import RegularExpression


class DFA(Automaton):
    """
    Represent a deterministic finite automaton.

    A DFA transition may be labeled only with ``a`` or ``b``.  For each
    source state and input symbol, exactly one transition must exist.
    Self-loops are valid transitions and may be used to make the transition
    function total.

    Attributes:
        states (list[State]): A list of all states in the DFA.
        transitions (list[Transition]): A list of all transitions in the DFA.
        start_state (State | None): The start state of the DFA.
    """

    def __init__(
            self
        ) -> None:
        """Create an empty DFA with no states, transitions, or start state."""
        super().__init__()

    def __str__(
            self
        ) -> str:
        """
        Return the DFA in comma-separated definition format.

        States are listed before transitions, with no spaces between
        comma-separated definitions.

        Returns:
            str: The serialized DFA definition.
        """
        definitions = [str(state) for state in self.states]
        definitions.extend(str(transition) for transition in self.transitions)
        return ",".join(definitions)

    def add_transition(
            self,
            start_name: int,
            end_name: int,
            expression: RegularExpression
        ) -> Transition:
        """
        Add a deterministic ``a`` or ``b`` transition.

        Args:
            start_name (int): The numeric name of the starting state.
            end_name (int): The numeric name of the ending state.
            expression (RegularExpression): The symbol labeling the transition.

        Raises:
            TypeError: If a state name or expression has the wrong type.
            ValueError: If a state does not exist, the label is not ``a`` or
                ``b``, or another transition already uses the same source
                state and label.

        Returns:
            Transition: The newly created transition.
        """
        if not isinstance(expression, RegularExpression):
            raise TypeError("DFA transition expression must be a RegularExpression.")

        if (
            expression != RegularExpression.a()
            and expression != RegularExpression.b()
        ):
            raise ValueError(
                "DFA transitions can only be labeled with 'a' or 'b'."
            )

        # Validate the endpoint names before checking determinism so invalid
        # calls receive the same boundary errors as Automaton.add_transition.
        if not isinstance(start_name, int) or isinstance(start_name, bool):
            raise TypeError("Start state name must be an integer.")

        if not isinstance(end_name, int) or isinstance(end_name, bool):
            raise TypeError("End state name must be an integer.")

        if self.get_state(start_name) is None or self.get_state(end_name) is None:
            raise ValueError("Start or end state does not exist.")

        if any(
            transition.start.name == start_name
            and transition.expression == expression
            for transition in self.transitions
        ):
            raise ValueError(
                "A DFA cannot have multiple transitions for the same state and symbol."
            )

        return super().add_transition(start_name, end_name, expression)

    def get_transition(
            self,
            start_name: int,
            expression: RegularExpression
        ) -> Transition | None:
        """
        Find the transition for a state and input symbol.

        Args:
            start_name (int): The numeric name of the source state.
            expression (RegularExpression): The input symbol to match.

        Raises:
            TypeError: If the state name or expression has the wrong type.
            ValueError: If the expression is not ``a`` or ``b``.

        Returns:
            Transition | None: The matching transition, or None when the DFA
                has no transition for the state and symbol.
        """
        if not isinstance(start_name, int) or isinstance(start_name, bool):
            raise TypeError("Start state name must be an integer.")

        if not isinstance(expression, RegularExpression):
            raise TypeError("DFA transition expression must be a RegularExpression.")

        if (
            expression != RegularExpression.a()
            and expression != RegularExpression.b()
        ):
            raise ValueError("DFA transitions can only be labeled with 'a' or 'b'.")

        return next(
            (
                transition
                for transition in self.transitions
                if transition.start.name == start_name
                and transition.expression == expression
            ),
            None,
        )

    def validate_complete(
            self
        ) -> bool:
        """
        Check the DFA start state, endpoints, labels, and determinism.

        The start state must be q0.  Every transition must reference declared
        states, use ``a`` or ``b``, and have a unique source-state/symbol pair.
        Every state must have one outgoing transition for each symbol.

        Returns:
            bool: True when the DFA satisfies these structural constraints.
        """
        if self.start_state is None or self.start_state not in self.states:
            return False

        if self.start_state.name != 0:
            return False

        seen: list[tuple[int, str]] = []

        for transition in self.transitions:
            if (
                transition.start not in self.states
                or transition.end not in self.states
            ):
                return False

            if (
                transition.expression != RegularExpression.a()
                and transition.expression != RegularExpression.b()
            ):
                return False

            key = (transition.start.name, str(transition.expression))
            if key in seen:
                return False

            seen.append(key)

        return all(
            (state.name, symbol) in seen
            for state in self.states
            for symbol in ("a", "b")
        )

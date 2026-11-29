"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

"""

from regex import RegularExpression

from .dfa import DFA


class DFASimulator:
    # Run a DFA on a string and record its output.

    def __init__(self, dfa: DFA) -> None:
        # Store a complete DFA.
        if not isinstance(dfa, DFA):
            raise TypeError("Expected a DFA.")
        if not dfa.validate_complete():
            raise ValueError("The DFA needs an a and b arrow from every state.")
        self.dfa = dfa

    def simulate(self, text: str) -> list[str]:
        # Return each step followed by accept or reject.
        if not isinstance(text, str):
            raise TypeError("The input must be a string.")

        state = self.dfa.start_state
        output = []

        for char in text:
            if char == "a":
                label = RegularExpression.a()
            elif char == "b":
                label = RegularExpression.b()
            else:
                raise ValueError("The string can only contain a and b.")

            arrow = self.dfa.get_transition(state.name, label)
            state = arrow.end
            output.append(f"{state.to_string(False)} {char}")

        if state.is_accepting:
            output.append("accept")
        else:
            output.append("reject")

        return output
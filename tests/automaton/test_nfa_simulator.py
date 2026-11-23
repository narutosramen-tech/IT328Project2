"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from automaton import NFA, NFASimulator, State
from regex import RegularExpression


class TestNFASimulator(unittest.TestCase):
    """Check NFA epsilon-closure computation."""

    def test_epsilon_closure_follows_a_chain_and_includes_start_states(
            self
        ) -> None:
        """Verify closure follows multiple epsilon transitions."""
        nfa = NFA()
        nfa.add_state(0)
        nfa.add_state(1)
        nfa.add_state(2)
        nfa.set_start_state(0)
        nfa.add_transition(0, 1, RegularExpression.epsilon())
        nfa.add_transition(1, 2, RegularExpression.epsilon())

        closure = NFASimulator(nfa).epsilon_closure({nfa.get_state(0)})

        self.assertEqual({state.name for state in closure}, {0, 1, 2})

    def test_epsilon_closure_handles_branches_and_cycles(
            self
        ) -> None:
        """Verify closure visits all branches without looping on cycles."""
        nfa = NFA()
        for name in range(4):
            nfa.add_state(name)
        nfa.set_start_state(0)
        nfa.add_transition(0, 1, RegularExpression.epsilon())
        nfa.add_transition(0, 2, RegularExpression.epsilon())
        nfa.add_transition(1, 3, RegularExpression.epsilon())
        nfa.add_transition(3, 0, RegularExpression.epsilon())

        closure = NFASimulator(nfa).epsilon_closure({nfa.get_state(0)})

        self.assertEqual({state.name for state in closure}, {0, 1, 2, 3})

    def test_epsilon_closure_rejects_undeclared_states(
            self
        ) -> None:
        """Verify closure rejects states not declared by the NFA."""
        nfa = NFA()
        nfa.add_state(0)
        nfa.set_start_state(0)

        with self.assertRaises(ValueError):
            NFASimulator(nfa).epsilon_closure({State(9)})


if __name__ == "__main__":
    unittest.main()

"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from automaton import NFA
from regex import RegularExpression


class TestNFA(unittest.TestCase):
    """Check NFA construction, validation, transitions, and formatting."""

    def make_basic_nfa(
            self
        ) -> NFA:
        """Create a reusable two-state NFA for unit tests."""
        nfa = NFA()
        nfa.add_state(0)
        nfa.add_state(1, True)
        nfa.set_start_state(0)
        return nfa

    def test_add_states_and_set_start_state(
            self
        ) -> None:
        """Verify that states, the q0 start state, and accepting states work."""
        nfa = self.make_basic_nfa()

        self.assertEqual([state.name for state in nfa.states], [0, 1])
        self.assertEqual(nfa.start_state.name, 0)
        self.assertEqual([state.name for state in nfa.get_accepting_states()], [1])

    def test_duplicate_and_invalid_states_are_rejected(
            self
        ) -> None:
        """Verify duplicate, non-integer, and negative state names fail."""
        nfa = NFA()
        nfa.add_state(0)

        with self.assertRaises(ValueError):
            nfa.add_state(0)

        with self.assertRaises(TypeError):
            nfa.add_state("0")  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            nfa.add_state(-1)

    def test_add_valid_nfa_transitions(
            self
        ) -> None:
        """Verify that a, b, and epsilon transitions are accepted."""
        nfa = self.make_basic_nfa()
        nfa.add_transition(0, 1, RegularExpression.a())
        nfa.add_transition(0, 1, RegularExpression.b())
        nfa.add_transition(1, 1, RegularExpression.epsilon())

        self.assertEqual(len(nfa.transitions), 3)
        self.assertTrue(nfa.validate_complete())

    def test_parallel_transitions_are_preserved(
            self
        ) -> None:
        """Verify that NFA parallel transitions remain separate."""
        nfa = self.make_basic_nfa()
        nfa.add_transition(0, 1, RegularExpression.a())
        nfa.add_transition(0, 1, RegularExpression.b())

        self.assertEqual(len(nfa.get_transitions(0, 1)), 2)

    def test_invalid_transition_labels_and_endpoints_are_rejected(
            self
        ) -> None:
        """Verify compound, incorrectly typed, and undeclared labels fail."""
        nfa = self.make_basic_nfa()

        with self.assertRaises(ValueError):
            nfa.add_transition(0, 1, RegularExpression.a().union(RegularExpression.b()))

        with self.assertRaises(TypeError):
            nfa.add_transition(0, 1, "a")  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            nfa.add_transition(0, 2, RegularExpression.a())

    def test_start_state_validation_and_formatting(
            self
        ) -> None:
        """Verify q0 is required and output lists states before transitions."""
        nfa = self.make_basic_nfa()
        nfa.add_transition(0, 1, RegularExpression.a())

        self.assertTrue(nfa.validate_complete())
        self.assertEqual(str(nfa), "q0,q1f,q0-a->q1")

        invalid_nfa = NFA()
        invalid_nfa.add_state(1)
        invalid_nfa.set_start_state(1)
        self.assertFalse(invalid_nfa.validate_complete())

    def test_remove_state_and_transitions(
            self
        ) -> None:
        """Verify removal cleans connected states and all parallel edges."""
        nfa = self.make_basic_nfa()
        nfa.add_transition(0, 1, RegularExpression.a())
        nfa.add_transition(0, 1, RegularExpression.b())

        nfa.remove_transition(0, 1)
        self.assertEqual(nfa.get_transitions(0, 1), [])

        nfa.add_transition(0, 1, RegularExpression.a())
        nfa.remove_state(1)
        self.assertIsNone(nfa.get_state(1))
        self.assertEqual(nfa.transitions, [])


if __name__ == "__main__":
    unittest.main()

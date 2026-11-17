"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from automaton import DFA
from regex import RegularExpression


class TestDFA(unittest.TestCase):
    """Check DFA transition determinism, validation, lookup, and formatting."""

    def make_basic_dfa(
            self
        ) -> DFA:
        """Create a reusable two-state DFA for unit tests."""
        dfa = DFA()
        dfa.add_state(0)
        dfa.add_state(1, True)
        dfa.set_start_state(0)
        return dfa

    def test_add_valid_transitions_and_lookup(
            self
        ) -> None:
        """Verify one a and one b transition can leave the same state."""
        dfa = self.make_basic_dfa()
        a_transition = dfa.add_transition(0, 1, RegularExpression.a())
        b_transition = dfa.add_transition(0, 0, RegularExpression.b())

        self.assertIs(dfa.get_transition(0, RegularExpression.a()), a_transition)
        self.assertIs(dfa.get_transition(0, RegularExpression.b()), b_transition)
        self.assertIsNone(dfa.get_transition(1, RegularExpression.a()))
        self.assertTrue(dfa.validate_complete())

    def test_duplicate_state_symbol_transition_is_rejected(
            self
        ) -> None:
        """Verify determinism rejects a second transition for one symbol."""
        dfa = self.make_basic_dfa()
        dfa.add_transition(0, 1, RegularExpression.a())

        with self.assertRaises(ValueError):
            dfa.add_transition(0, 0, RegularExpression.a())

    def test_epsilon_compound_and_empty_set_labels_are_rejected(
            self
        ) -> None:
        """Verify DFA labels are restricted to the alphabet symbols."""
        dfa = self.make_basic_dfa()

        invalid_labels = [
            RegularExpression.epsilon(),
            RegularExpression.empty_set(),
            RegularExpression.a().union(RegularExpression.b()),
        ]

        for label in invalid_labels:
            with self.subTest(label=str(label)):
                with self.assertRaises(ValueError):
                    dfa.add_transition(0, 1, label)

    def test_invalid_endpoints_and_start_state_fail_validation(
            self
        ) -> None:
        """Verify undeclared endpoints and a non-q0 start are rejected."""
        dfa = self.make_basic_dfa()

        with self.assertRaises(ValueError):
            dfa.add_transition(0, 2, RegularExpression.a())

        invalid_dfa = DFA()
        invalid_dfa.add_state(1)
        invalid_dfa.set_start_state(1)
        self.assertFalse(invalid_dfa.validate_complete())

    def test_string_lists_states_before_transitions(
            self
        ) -> None:
        """Verify DFA output uses the required comma-separated format."""
        dfa = self.make_basic_dfa()
        dfa.add_transition(0, 1, RegularExpression.a())

        self.assertEqual(str(dfa), "q0,q1f,q0-a->q1")


if __name__ == "__main__":
    unittest.main()

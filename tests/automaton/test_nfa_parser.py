"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from automaton import NFAParser


class TestNFAParser(unittest.TestCase):
    """Check parsing of valid and invalid NFA definitions."""

    def test_parse_minimal_nfa_and_whitespace(
            self
        ) -> None:
        """Verify minimal definitions and insignificant whitespace parse."""
        nfa = NFAParser(" q0, q1f, q0 - a -> q1 ").parse()

        self.assertEqual(str(nfa), "q0,q1f,q0-a->q1")
        self.assertEqual(nfa.start_state.name, 0)

    def test_parse_accepting_epsilon_self_loop_and_parallel_transitions(
            self
        ) -> None:
        """Verify accepting states, epsilon edges, loops, and parallel edges."""
        nfa = NFAParser(
            "q0,q1f,q2f,q0-a->q0,q0-e->q1,q0-a->q2"
        ).parse()

        self.assertEqual([state.name for state in nfa.get_accepting_states()], [1, 2])
        self.assertEqual(len(nfa.get_self_loops(0)), 1)
        self.assertEqual(len(nfa.get_transitions(0, 2)), 1)
        self.assertTrue(nfa.get_transitions(0, 1)[0].expression.is_epsilon())

    def test_reject_empty_non_string_and_malformed_input(
            self
        ) -> None:
        """Verify empty, non-string, malformed, and unsupported input fails."""
        with self.assertRaises(TypeError):
            NFAParser(None).parse()  # type: ignore[arg-type]

        with self.assertRaises(ValueError):
            NFAParser("   ").parse()

        with self.assertRaises(ValueError):
            NFAParser("state0,q1f").parse()

        with self.assertRaises(ValueError):
            NFAParser("q0,q1f,q0-c->q1").parse()

    def test_reject_empty_set_transition_label(
            self
        ) -> None:
        """Verify the reusable empty-set expression is not valid NFA input."""
        with self.assertRaises(ValueError):
            NFAParser("q0,q1f,q0-es->q1").parse()

    def test_reject_structurally_invalid_definitions(
            self
        ) -> None:
        """Verify q0, declared endpoints, unique states, and endpoint syntax."""
        invalid_definitions = [
            "q1f",
            "q0,q0",
            "q0,q0-a->q1",
            "q0,q1f,q0-a->q1f",
        ]

        for definition in invalid_definitions:
            with self.subTest(definition=definition):
                with self.assertRaises(ValueError):
                    NFAParser(definition).parse()


if __name__ == "__main__":
    unittest.main()

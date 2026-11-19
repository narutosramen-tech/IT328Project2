"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import io
import unittest
from contextlib import redirect_stderr

from automaton import DFAParser
from regex import RegularExpression


class TestDFAParser(unittest.TestCase):
    """Check parsing of valid and invalid DFA definitions."""

    def test_parse_valid_dfa_and_whitespace(
            self
        ) -> None:
        """Verify states, accepting markers, transitions, and whitespace."""
        dfa = DFAParser(
            " q0, q1f, q0 - a -> q1, q0-b->q0, "
            "q1-a->q1, q1-b->q0 "
        ).parse()

        self.assertEqual(
            str(dfa),
            "q0,q1f,q0-a->q1,q0-b->q0,q1-a->q1,q1-b->q0",
        )
        self.assertEqual(dfa.start_state.name, 0)
        self.assertEqual([state.name for state in dfa.get_accepting_states()], [1])

    def test_reject_incomplete_transition_function(
            self
        ) -> None:
        """Verify every state needs both symbol transitions."""
        with self.assertRaises(ValueError):
            DFAParser("q0,q1f,q0-a->q0,q1-b->q1").parse()

    def test_parse_self_loops_for_complete_transition_function(
            self
        ) -> None:
        """Verify self-loops can supply every required transition."""
        dfa = DFAParser(
            "q0,q1f,q0-a->q0,q0-b->q0,q1-a->q1,q1-b->q1"
        ).parse()

        self.assertEqual(len(dfa.get_self_loops(0)), 2)
        self.assertTrue(dfa.validate_complete())

    def test_reject_empty_non_string_and_malformed_input_with_diagnostic(
            self
        ) -> None:
        """Verify invalid syntax raises and emits a descriptive diagnostic."""
        with self.assertRaises(TypeError):
            DFAParser(None).parse()  # type: ignore[arg-type]

        for definition in ("   ", "state0,q1f", "q0,q1f,q0-c->q1"):
            with self.subTest(definition=definition):
                diagnostics = io.StringIO()
                with redirect_stderr(diagnostics):
                    with self.assertRaises(ValueError):
                        DFAParser(definition).parse()
                self.assertIn("DFA parse error:", diagnostics.getvalue())

    def test_reject_epsilon_and_other_non_dfa_labels(
            self
        ) -> None:
        """Verify epsilon and regex-style labels cannot enter a DFA."""
        for definition in (
            "q0,q1,q0-e->q1",
            "q0,q1,q0-aUb->q1",
            "q0,q1,q0-es->q1",
        ):
            with self.subTest(definition=definition):
                with self.assertRaises(ValueError):
                    DFAParser(definition).parse()

    def test_reject_invalid_structure_and_nondeterminism(
            self
        ) -> None:
        """Verify q0, endpoints, duplicates, and determinism are enforced."""
        invalid_definitions = (
            "q1f",
            "q0,q0",
            "q0,q0-a->q1",
            "q0,q1,q0-a->q1,q0-a->q0",
            "q0,q1,q0-a->q1f",
            "q0,q1,q0-a->q1->q0",
        )

        for definition in invalid_definitions:
            with self.subTest(definition=definition):
                with self.assertRaises(ValueError):
                    DFAParser(definition).parse()


if __name__ == "__main__":
    unittest.main()

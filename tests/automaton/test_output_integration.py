import unittest

from automaton import DFAParser, DFASimulator, NFAParser, NFASimulator


class TestOutputIntegration(unittest.TestCase):
    """Check the exact trace data handed to the command-line program."""

    def test_dfa_trace_and_final_result(
            self
        ) -> None:
        """Read a DFA definition and trace an input through rejection."""
        dfa = DFAParser(
            "q0,q1f,q0-a->q1,q0-b->q0,q1-a->q1,q1-b->q0"
        ).parse()

        self.assertEqual(
            DFASimulator(dfa).simulate("ab"),
            ["q1 a", "q0 b", "reject"],
        )

    def test_nfa_traces_each_thread_and_rejects_first(
            self
        ) -> None:
        """Keep both branches and their separate final results."""
        nfa = NFAParser(
            "q0,q1,q2,q3f,q0-a->q2,q0-a->q1,q1-b->q3"
        ).parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("ab"),
            [
                ["q2 a", "reject"],
                ["q1 a", "q3 b", "accept"],
            ],
        )

    def test_dfa_acceptance_on_empty_input(
            self
        ) -> None:
        """Report only the final result when no character is read."""
        dfa = DFAParser("q0f,q0-a->q0,q0-b->q0").parse()

        self.assertEqual(DFASimulator(dfa).simulate(""), ["accept"])

    def test_nfa_thread_with_no_first_transition(
            self
        ) -> None:
        """Return a rejection without a state line if no arrow is taken."""
        nfa = NFAParser("q0,q1f,q0-b->q1").parse()

        self.assertEqual(NFASimulator(nfa).simulate("a"), [["reject"]])


if __name__ == "__main__":
    unittest.main()

import unittest

from automaton import DFA, DFAParser, DFASimulator


class TestDFASimulator(unittest.TestCase):
    def test_accept(self):
        dfa = DFAParser(
            "q0,q1f,q0-a->q1,q0-b->q0,q1-a->q1,q1-b->q1"
        ).parse()

        result = DFASimulator(dfa).simulate("ab")
        self.assertEqual(result, ["q1 a", "q1 b", "accept"])

    def test_reject_and_empty_string(self):
        dfa = DFAParser("q0,q0-a->q0,q0-b->q0").parse()
        simulator = DFASimulator(dfa)

        self.assertEqual(simulator.simulate("a"), ["q0 a", "reject"])
        self.assertEqual(simulator.simulate(""), ["reject"])

    def test_bad_input_and_missing_arrows(self):
        dfa = DFAParser("q0f,q0-a->q0,q0-b->q0").parse()

        with self.assertRaises(ValueError):
            DFASimulator(dfa).simulate("c")

        incomplete = DFA()
        incomplete.add_state(0)
        incomplete.set_start_state(0)

        with self.assertRaises(ValueError):
            DFASimulator(incomplete)
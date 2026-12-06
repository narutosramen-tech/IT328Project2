"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import unittest

from automaton import NFA, NFAParser, NFASimulator, State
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

    def test_simulate_follows_initial_and_later_epsilon_paths(
            self
        ) -> None:
        """Follow epsilon paths before and after reading a character."""
        nfa = NFAParser(
            "q0,q1,q2,q3,q4f,q0-e->q1,q1-a->q2,q2-e->q3,q3-b->q4"
        ).parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("ab"),
            [
                ["reject"],
                ["q1 e", "q2 a", "reject"],
                ["q1 e", "q2 a", "q3 e", "q4 b", "accept"],
            ],
        )

    def test_simulate_preserves_initial_epsilon_path_when_input_fails(
            self
        ) -> None:
        """Keep the initial epsilon transition in a rejecting trace."""
        nfa = NFAParser(
            "q0,q1,q2,q3f,q4,q0-e->q1,q1-b->q3"
        ).parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("aaa"),
            [
                ["reject"],
                ["q1 e", "reject"],
            ],
        )

    def test_simulate_keeps_parallel_threads_and_rejects_first(
            self
        ) -> None:
        """Keep duplicate paths separate and put rejections first."""
        nfa = NFAParser(
            "q0,q1f,q2,q0-a->q1,q0-a->q2,q0-a->q1"
        ).parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("a"),
            [
                ["q2 a", "reject"],
                ["q1 a", "accept"],
                ["q1 a", "accept"],
            ],
        )

    def test_simulate_orders_state_names_numerically(
            self
        ) -> None:
        """Keep q2 before q10 regardless of transition order."""
        nfa = NFAParser("q0,q10,q2,q0-a->q10,q0-a->q2").parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("a"),
            [["q2 a", "reject"], ["q10 a", "reject"]],
        )

    def test_simulate_keeps_all_threads_through_a_loop(
            self
        ) -> None:
        """Continue every active branch across multiple characters."""
        nfa = NFAParser(
            "q0,q1,q2f,q0-a->q0,q0-a->q1,q1-b->q2"
        ).parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("ab"),
            [
                ["q0 a", "reject"],
                ["q1 a", "q2 b", "accept"],
            ],
        )

    def test_simulate_empty_input_can_accept_by_epsilon(
            self
        ) -> None:
        """Check the initial closure when no character is read."""
        nfa = NFAParser("q0,q1f,q0-e->q1").parse()

        self.assertEqual(
            NFASimulator(nfa).simulate(""),
            [["reject"], ["q1 e", "accept"]],
        )

        accepting_start = NFAParser("q0f").parse()
        self.assertEqual(NFASimulator(accepting_start).simulate(""), [["accept"]])

    def test_simulate_rejects_when_all_threads_stop(
            self
        ) -> None:
        """Do not bring back a thread after its active set becomes empty."""
        nfa = NFAParser("q0,q1f,q0-a->q1").parse()

        self.assertEqual(
            NFASimulator(nfa).simulate("ab"),
            [["q1 a", "reject"]],
        )

    def test_simulate_rejects_invalid_input_and_machine(
            self
        ) -> None:
        """Reject invalid characters, values, and missing start states."""
        nfa = NFAParser("q0").parse()
        simulator = NFASimulator(nfa)

        with self.assertRaises(TypeError):
            simulator.simulate(None)

        with self.assertRaises(ValueError):
            simulator.simulate("ac")

        with self.assertRaises(ValueError):
            NFASimulator(NFA()).simulate("a")


if __name__ == "__main__":
    unittest.main()

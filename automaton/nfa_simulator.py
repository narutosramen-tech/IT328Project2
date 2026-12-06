"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

from collections import deque

from regex import RegularExpression

from .nfa import NFA
from .state import State


class NFASimulator:
    """
    Provide reusable NFA simulation helpers.

    Attributes:
        nfa (NFA): The nondeterministic finite automaton being simulated.
    """

    nfa: NFA

    def __init__(
            self,
            nfa: NFA
        ) -> None:
        """
        Create an NFA simulator for the supplied automaton.

        Args:
            nfa (NFA): The NFA whose transitions will be inspected.

        Raises:
            TypeError: If ``nfa`` is not an NFA.
        """
        if not isinstance(nfa, NFA):
            raise TypeError("NFASimulator requires an NFA.")

        self.nfa = nfa

    def epsilon_closure(
            self,
            states: set[State]
        ) -> set[State]:
        """
        Find every state reachable through zero or more epsilon transitions.

        The supplied states are included in the result.  A visited set keeps
        epsilon cycles from causing repeated work or infinite traversal.  The
        method can be called for the initial ``q0`` state and after each input
        transition during NFA simulation.

        Args:
            states (set[State]): States from which epsilon traversal begins.

        Raises:
            TypeError: If ``states`` is not a set of State objects.
            ValueError: If a supplied state is not part of this NFA.

        Returns:
            set[State]: The supplied states and all epsilon-reachable states.
        """
        if not isinstance(states, set):
            raise TypeError("states must be a set of State objects.")

        if any(not isinstance(state, State) for state in states):
            raise TypeError("states must be a set of State objects.")

        if any(state not in self.nfa.states for state in states):
            raise ValueError("Every state must belong to the NFA.")

        closure = set(states)
        pending = list(states)

        while pending:
            current = pending.pop()

            for transition in self.nfa.transitions:
                if (
                    transition.start == current
                    and transition.expression.is_epsilon()
                    and transition.end not in closure
                ):
                    closure.add(transition.end)
                    pending.append(transition.end)

        return closure

    def _epsilon_closure_threads(
            self,
            threads: list[tuple[State, list[str]]]
        ) -> list[tuple[State, list[str]]]:
        """Expand epsilon paths while preserving each thread's trace.

        Args:
            threads (list[tuple[State, list[str]]]): States and traces from
                which epsilon traversal should begin.

        Returns:
            list[tuple[State, list[str]]]: One state and trace for every
                epsilon-reachable thread. Epsilon cycles are stopped per path.
        """
        pending: deque[tuple[State, list[str], set[State]]] = deque(
            (state, trace, {state}) for state, trace in threads
        )
        expanded: list[tuple[State, list[str]]] = []

        while pending:
            state, trace, path_states = pending.popleft()
            expanded.append((state, trace))

            epsilon_transitions = sorted(
                (
                    transition for transition in self.nfa.transitions
                    if (
                        transition.start == state
                        and transition.expression.is_epsilon()
                    )
                ),
                key=lambda transition: transition.end.name,
            )

            for transition in epsilon_transitions:
                if transition.end in path_states:
                    continue

                next_trace = trace + [
                    f"{transition.end.to_string(False)} e"
                ]
                pending.append(
                    (
                        transition.end,
                        next_trace,
                        path_states | {transition.end},
                    )
                )

        return expanded

    def simulate(
            self,
            text: str
        ) -> list[list[str]]:
        """
        Run the NFA and keep a separate trace for every thread.

        A matching transition creates a new thread with its own trace. Epsilon
        transitions are included in that trace and closure is checked before
        input and after each transition. A thread rejects as soon as it cannot
        read a character. Completed rejecting threads come before accepting
        threads.

        Args:
            text (str): A string containing only a and b.

        Raises:
            TypeError: If text is not a string.
            ValueError: If text has another character or the NFA is invalid.

        Returns:
            list[list[str]]: One trace per thread, each ending in a result.
        """
        if not isinstance(text, str):
            raise TypeError("The input must be a string.")

        if any(char not in "ab" for char in text):
            raise ValueError("The string can only contain a and b.")

        if not self.nfa.validate_complete():
            raise ValueError("The NFA needs a valid q0 start state.")

        threads = self._epsilon_closure_threads(
            [(self.nfa.start_state, [])]
        )
        finished: list[list[str]] = []

        for char in text:
            label = RegularExpression.a() if char == "a" else RegularExpression.b()
            next_seeds: list[tuple[State, list[str]]] = []

            for state, trace in threads:
                matches = sorted(
                    (
                        transition for transition in self.nfa.transitions
                        if transition.start == state and transition.expression == label
                    ),
                    key=lambda transition: transition.end.name,
                )
                if not matches:
                    finished.append(trace + ["reject"])

                for transition in matches:
                    line = f"{transition.end.to_string(False)} {char}"
                    next_seeds.append((transition.end, trace + [line]))

            threads = self._epsilon_closure_threads(next_seeds)

        for state, trace in threads:
            result = "accept" if state.is_accepting else "reject"
            finished.append(trace + [result])

        finished.sort(key=lambda trace: trace[-1] == "accept")
        return finished

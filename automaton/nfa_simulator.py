"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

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

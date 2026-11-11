"""Core automaton types reused and adapted from Project 1."""

from .automaton import Automaton
from .nfa import NFA
from .nfa_parser import NFAParser
from .state import State
from .transition import Transition

__all__ = [
    "Automaton",
    "NFA",
    "NFAParser",
    "State",
    "Transition",
]


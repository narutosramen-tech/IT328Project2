"""
Authors: Jon Bailey, Thomas Hrycenko, and Tolu Olatunbosun

All code was written by students and all comments were written by AI.
"""

import sys

from automaton import DFA, DFAParser, DFASimulator, NFA, NFAParser, NFASimulator


Machine = DFA | NFA


def _is_back_command(value: str) -> bool:
    """Return whether input requests a return to the main menu."""
    return value.strip().lower() == "q"


def _is_quit_command(value: str) -> bool:
    """Return whether input requests that the CLI terminate."""
    return value.strip().lower() == "quit"


def _read_machine(
        machine_type: str
    ) -> tuple[Machine | None, bool]:
    """
    Read and parse one machine, retrying after invalid definitions.

    Args:
        machine_type (str): Either ``DFA`` or ``NFA``.

    Returns:
        tuple[Machine | None, bool]: The parsed machine and whether the user
            requested program termination.
    """
    parser_type = DFAParser if machine_type == "DFA" else NFAParser

    while True:
        definition = input(
            f"Enter {machine_type} definition (q to return, quit to exit): "
        )

        # The short escape command returns to the mode-selection menu.
        if _is_back_command(definition):
            return None, False

        # The longer escape command exits from any prompt.
        if _is_quit_command(definition):
            return None, True

        try:
            return parser_type(definition).parse(), False
        except (TypeError, ValueError) as error:
            print(f"Invalid {machine_type} definition: {error}", file=sys.stderr)


def _print_dfa_trace(trace: list[str]) -> None:
    """Print the DFA trace one machine-readable line at a time."""
    for line in trace:
        print(line)


def _print_nfa_trace(traces: list[list[str]]) -> None:
    """Print one joined machine-readable line for each NFA thread."""
    for trace in traces:
        print(" ".join(trace))


def _run_machine(machine: Machine) -> bool:
    """
    Repeatedly simulate input strings on one already-parsed machine.

    Args:
        machine (Machine): The DFA or NFA to reuse for each input string.

    Returns:
        bool: True when the user requested program termination.
    """
    simulator = (
        DFASimulator(machine)
        if isinstance(machine, DFA)
        else NFASimulator(machine)
    )

    while True:
        text = input(
            "Enter input string (q for main menu, quit to exit): "
        )

        # These commands are checked before simulation so they are not treated
        # as invalid alphabet characters.
        if _is_back_command(text):
            return False
        if _is_quit_command(text):
            return True

        try:
            result = simulator.simulate(text)
        except (TypeError, ValueError) as error:
            print(f"Invalid input string: {error}", file=sys.stderr)
            continue

        if isinstance(simulator, DFASimulator):
            _print_dfa_trace(result)
        else:
            _print_nfa_trace(result)

        # Keep the parsed machine available for another input string, while
        # requiring an explicit escape command for the other destinations.
        while True:
            next_action = input(
                "Press Enter for another string, q for the main menu, "
                "or quit to exit: "
            )
            if not next_action.strip():
                break
            if _is_back_command(next_action):
                return False
            if _is_quit_command(next_action):
                return True
            print("Invalid choice. Press Enter, q, or quit.", file=sys.stderr)


def main() -> None:
    """Run the interactive DFA/NFA command-line interface."""
    while True:
        print("\nSelect a machine to run:")
        print("1. DFA")
        print("2. NFA")

        choice = input("Choice (q to quit): ").strip().lower()

        # Only the main menu's q command is needed to leave the program.
        if choice in {"q", "quit"}:
            return
        if choice not in {"1", "2"}:
            print("Invalid choice. Select 1 for DFA or 2 for NFA.", file=sys.stderr)
            continue

        machine_type = "DFA" if choice == "1" else "NFA"
        machine, should_quit = _read_machine(machine_type)
        if should_quit:
            return
        if machine is None:
            continue

        if _run_machine(machine):
            return


if __name__ == "__main__":
    main()

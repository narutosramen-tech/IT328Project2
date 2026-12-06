# IT328 Programming Project 2: DFA and NFA Simulation

This project implements programs that run deterministic finite automata (DFAs)
and nondeterministic finite automata (NFAs) on input strings over the alphabet
`{a,b}`. Each simulator reports its state or active NFA threads after input is
read and finishes with `accept` or `reject`.

The assignment is due at 11:59 PM on December 6. The team submits one ZIP file
containing the code and report. The report and demonstration must identify all
team members and describe each member's contribution.

## Status

The DFA and NFA models and parsers are implemented. The DFA simulator now
records the state after each character and returns accept or reject.
NFA simulation, the CLI, exact output format, report, and demo are still in
development.

## Assignment requirements

For each problem, the team must:

- Design and implement an algorithm.
- Explain the major algorithm steps in the report.
- Reference the relevant source code in the report.
- Include a worked example.
- Provide clear, documented code.
- Identify portions written with AI assistance.
- Demonstrate the program using the instructor's test cases.

### Problem 1: DFA simulation

Run a deterministic finite automaton on a string. A DFA has exactly one
transition for each state and input symbol. DFA transitions may be labeled `a`
or `b`; epsilon transitions are invalid for DFA input.

### Problem 2: NFA simulation

Run a nondeterministic finite automaton on a string. An NFA may have multiple
transitions for the same state and symbol, and may use epsilon transitions
labeled `e`. The simulator must follow all active paths and compute epsilon
closure before the first character and after each transition step.

## Input format

The machine definition lists all state declarations first, followed by comma-
separated transitions. State `q0` is the start state, and an `f` suffix marks an
accepting state.

```text
q0f,q1,q2,q0-b->q0,q0-a->q1,q1-b->q1,q1-a->q2,q2-a->q2,q2-b->q2
```

Transition endpoints do not include the accepting marker. Acceptance belongs in
the state declaration.

For NFAs, `e` represents an epsilon transition:

```text
q0,q1,q2f,q0-e->q1,q1-a->q1,q1-b->q2
```

Empty-set transitions are not part of the assignment input. The reusable
Project1 regex package may still contain an empty-set expression, but machine
parsers must reject empty-set transition labels.

States must be declared before transitions that reference them. Invalid state
names, duplicate states, undeclared transition endpoints, unsupported labels,
and malformed definitions should produce clear errors.

## Architecture

The project uses sibling concrete machine classes:

```text
Automaton
├── DFA
└── NFA
```

A DFA is mathematically a restricted NFA, but separate classes make DFA
determinism and NFA branching and epsilon behavior explicit.

The planned responsibilities are:

- `Automaton`: shared states, transitions, start-state, and accepting-state
  structure.
- `DFA` and `NFA`: machine-specific transition invariants.
- DFA and NFA parsers: machine-definition parsing and validation.
- `DFASimulator` and `NFASimulator`: execution, tracing, and acceptance.
- CLI: mode selection, input prompts, error reporting, and dispatch.
- `regex/`: reusable transition-label expression objects imported from Project1.

GNFA conversion and NFA-to-regex conversion are out of scope for this project.

## Planned CLI

The Project1 GNFA/regex conversion menu is replaced with a simulation menu:

```text
Select a machine to run:
1. DFA
2. NFA
```

After selecting a mode, the program will prompt separately for the machine
definition and input string. The parser and simulators should remain usable
without interactive input so they can be tested independently.

Run the interactive program from the project root with:

```bash
python main.py
```

Use `q` to return to the main menu and `quit` to exit from any prompt. After a
machine is parsed, multiple input strings can be simulated before returning to
the main menu.

## Output requirements

The final output must:

- Print the current DFA state and character just read for each input character.
- Print the current state for every active NFA thread and the character just
  read for each input character.
- Finish with exactly `accept` or `reject` according to the selected machine.
- Keep normal machine-readable output free of debug messages and unnecessary
  spaces.

NFA active states are printed in deterministic order, with one line for each
thread and trace entries separated by single spaces. Epsilon transitions are
shown as `<destination-state> e` so each thread retains its complete path.

## Project structure

```text
automaton/   Shared automaton types, DFA/NFA models, parsers, and simulators
regex/       Reusable regular-expression and transition-label objects
tests/       unittest-based parser, simulator, and integration tests
main.py      Interactive command-line entry point
ROADMAP.md   Work plan, dependencies, and completion criteria
```

## Testing

Run the complete test suite from the project root with:

```bash
python -m unittest discover -v
```

Relevant tests should cover valid and invalid machine definitions, accepting
and rejecting paths, empty input, loops, complete DFA transitions, NFA branching,
epsilon closure, duplicate destinations, exact trace output, and end-to-end CLI
behavior.

Before a change is committed, inspect the diff and run:

```bash
git diff --check
```

## AI-assisted work

TODO: List where AI assisted work.

- Comments
- Planning

## Contributions

TODO: Write your contributions here.

- Jon Bailey: Wrote DFA, and DFAParser classes.
- Tolu Olatunbosun: Implemented the DFA simulator and its tests.
- Thomas Hrycenko:

# IT328 Programming Project 2: DFA and NFA Simulation

This project implements programs that run deterministic finite automata (DFAs)
and nondeterministic finite automata (NFAs) on input strings over the alphabet
`{a,b}`. Each simulator reports its state or active NFA threads after input is
read and finishes with `accept` or `reject`.

The assignment is due at 11:59 PM on December 6. The team submits one ZIP file
containing the code and report. The report and demonstration must identify all
team members and describe each member's contribution.

## Status

The DFA and NFA models, parsers, simulators, trace formatting, and interactive
CLI are implemented. The automated tests cover the machine models, parser
validation, DFA execution, NFA epsilon closure and branching, and exact trace
results. The instructor test cases were dry-run, the demonstration was
recorded, and the project was submitted. The final report remains in progress.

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

The responsibilities are:

- `Automaton`: shared states, transitions, start-state, and accepting-state
  structure.
- `DFA` and `NFA`: machine-specific transition invariants.
- DFA and NFA parsers: machine-definition parsing and validation.
- `DFASimulator` and `NFASimulator`: execution, tracing, and acceptance.
- CLI: mode selection, input prompts, error reporting, and dispatch.
- `regex/`: reusable transition-label expression objects imported from Project1.

GNFA conversion and NFA-to-regex conversion are out of scope for this project.

## CLI workflow

The Project1 GNFA/regex conversion menu has been replaced with a simulation
menu:

```text
Select a machine to run:
1. DFA
2. NFA
```

After selecting a mode, the program prompts separately for the machine
definition and input string. Invalid definitions and input strings are
reported on standard error and the corresponding prompt is repeated. Once a
machine is parsed, the same machine can be used for multiple input strings.
Press Enter after a result to simulate another string, `q` to return to the
main menu, or `quit` to exit. `q` and `quit` are also available while entering
a machine definition; the main-menu `q`/`quit` exits the program.

Run the interactive program from the project root with:

```bash
python main.py
```

The parsers and simulators are reusable independently of interactive input, so
unit and integration tests can exercise them without driving the CLI.

## Output requirements

The implemented output contract is:

- Print the current DFA state and character just read for each input character.
- Print the current state for every active NFA thread and the character just
  read for each input character.
- Finish each DFA trace, or each NFA thread trace, with exactly `accept` or
  `reject` according to that path.
- Keep trace output on standard output and human-readable diagnostics on
  standard error. Normal output contains no debug messages or unnecessary
  spaces.

For a DFA, each consumed character produces one line in the form
`<destination-state> <character>`, followed by the final result. Empty input
therefore produces only `accept` or `reject`. For an NFA, the CLI prints one
space-separated line for each active thread. Epsilon transitions are shown as
`<destination-state> e` so each thread retains its complete path. Threads are
ordered deterministically, with rejecting completed threads before accepting
threads.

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

The test suite covers valid and invalid machine definitions, accepting and
rejecting paths, empty input, loops, complete DFA transitions, NFA branching,
epsilon closure, duplicate destinations, and exact simulator trace output.
The CLI uses these same parser and simulator components, while its interactive
prompt behavior is documented above.

Before a change is committed, inspect the diff and run:

```bash
git diff --check
```

The completed submission workflow included running the instructor's machine
definitions and input strings through `python main.py`, recording the demo,
reviewing the AI-assistance disclosure, and submitting the project. Do not
include caches or other generated files in future submission packages.

## AI-assisted work

AI assistance has been used for planning, comments, test-coverage review,
documentation drafting, and code review. Team members remain responsible for
reviewing, testing, correcting, and accepting the project changes.

## Contributions

Confirmed contributions are tracked in `DESCRIPTION.md`; update that table as
the team confirms additional implementation, report, demonstration, or
submission work.

- Jon Bailey: DFA model and parser, DFA transition validation, parser and DFA
  tests, epsilon-closure work and tests, and related documentation.
- Tolu Olatunbosun: DFA simulator and focused tests.
- Thomas Hyrcenko: `NFASimulator` class and focused tests.

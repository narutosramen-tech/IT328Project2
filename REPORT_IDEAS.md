# Project 2 Report Outline and Ideas

This file is a working outline for the IT328 Project 2 report. It should be
updated as implementation decisions, test results, and team contributions are
confirmed.

## 1. Cover page

- Course and assignment name.
- Team member names and GitHub identities, when available.
- Submission date.

## 2. Project overview

Explain that the project parses and simulates deterministic and
nondeterministic finite automata over the alphabet `{a,b}`. Summarize the two
assignment problems and the separation between parsing, machine models,
simulation, formatting, and the CLI.

Suggested source references:

- `README.md` for the project scope and input grammar.
- `automaton/automaton.py` for shared machine structure.
- `automaton/dfa.py` and `automaton/nfa.py` for machine-specific invariants.

## 3. Team contributions

Use the following table as the current contribution record. Replace pending
entries only after the team confirms the work and contributor identity.

| Contributor | GitHub identity | Confirmed work |
| --- | --- | --- |
| Jon Bailey | `narutosramen-tech` | DFA model, DFA parser, DFA transition validation, parser tests, and related project documentation. |
| Tolu Olatunbosun | `ToluO123` | Contributions to be confirmed from issues, commits, or team records. |
| Thomas Hrycenko | GitHub identity pending | Contributions and GitHub identity to be confirmed. |

The current GitHub issues describe work areas but do not assign completed work
to individual contributors. Do not convert an issue title into a contribution
claim without confirming who completed it.

## 4. Problem 1: DFA simulation

### 4.1 Definition and input format

- State declarations use `q<number>`; an `f` suffix marks acceptance.
- `q0` is the required start state.
- Transitions use `qX-a->qY` or `qX-b->qY`.
- A DFA has exactly one outgoing transition for each state and each symbol.
- Self-loops are valid transitions.
- Epsilon and empty-set labels are invalid DFA input.

### 4.2 DFA representation and validation

Describe how `DFA` extends `Automaton` without inheriting NFA behavior.
Explain deterministic transition uniqueness and complete transition coverage.

Suggested source references:

- `automaton/dfa.py`
- `automaton/state.py`
- `automaton/transition.py`

### 4.3 DFA parser

Explain tokenization, state parsing, accepting markers, transition parsing,
endpoint checks, and error reporting.

Suggested source reference: `automaton/dfa_parser.py`.

### 4.4 DFA simulation algorithm

Describe consuming the input left to right, looking up one transition per
symbol, producing the required per-character trace, and checking whether the
final state is accepting. Add the final simulator source reference when that
component is implemented.

### 4.5 DFA worked example

Use a small complete DFA, show its state declarations and transitions, then
trace an input such as `ababa` one character at a time. Explain why the final
state accepts or rejects the input.

## 5. Problem 2: NFA simulation

### 5.1 NFA representation and parser

Explain that NFAs allow zero or more destinations for a state and symbol and
may use `e` for epsilon transitions. Describe accepting states, parallel
transitions, declared endpoints, and rejection of empty-set input.

Suggested source references:

- `automaton/nfa.py`
- `automaton/nfa_parser.py`

### 5.2 Epsilon-closure algorithm

Explain computing epsilon-closure from `q0` before input consumption and from
each set of destinations after consuming a character. Include the worklist or
visited-state logic when the simulator is implemented.

### 5.3 NFA worked example

Use an NFA with at least one epsilon transition and one branching point. Show
the active states before input, after each character, and the final acceptance
decision.

## 6. Testing and validation

Discuss unit tests for:

- valid definitions and round-trip formatting;
- accepting states, q0, self-loops, and parallel NFA transitions;
- malformed tokens, duplicate states, and undeclared endpoints;
- invalid symbols, epsilon rules, and empty-set rejection;
- complete DFA transition functions;
- simulator traces, empty input, loops, branching, and acceptance.

Suggested test references:

- `tests/automaton/test_dfa.py`
- `tests/automaton/test_dfa_parser.py`
- `tests/automaton/test_nfa.py`
- `tests/automaton/test_nfa_parser.py`

Record the exact test command and any environment limitations in the final
report.

## 7. CLI and output contract

Document the DFA/NFA selection menu, separate machine and input prompts,
standard-output trace format, standard-error diagnostics, and final
`accept`/`reject` result once the contract is finalized.

## 8. AI-assisted work disclosure

Identify AI-assisted comments, planning, parser/test drafting, documentation,
and any code that was reviewed or revised with AI assistance. Distinguish AI
assistance from the team member who reviewed, tested, and accepted the work.

## 9. Conclusion and future work

Summarize the completed algorithms, validation guarantees, test coverage, and
any remaining limitations or assumptions.


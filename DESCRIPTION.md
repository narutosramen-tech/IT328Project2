# Project 2 Description

## Current project description

This Python project implements the foundation for simulating deterministic and
nondeterministic finite automata over the alphabet `{a,b}`. It adapts the
Project 1 automaton and regular-expression objects for Project 2 while keeping
machine parsing, automaton structure, simulation, trace formatting, and CLI
responsibilities separate.

The machine-definition format is a comma-separated list of state declarations
followed by transitions. States use names such as `q0` and `q2f`, where `f`
marks an accepting state. Transition endpoints do not include `f`.

```text
q0,q1f,q0-a->q1,q0-b->q0,q1-a->q1,q1-b->q0
```

NFAs may use `e` for epsilon transitions and may have parallel transitions.
DFAs may use only `a` and `b`, must be deterministic, and must define exactly
one transition for each symbol from every state. Self-loops may satisfy this
requirement. Empty-set transitions are not valid machine input for either
machine type.

## Current implementation status

Completed or substantially implemented:

- Imported and retained the reusable `regex/` package.
- Implemented shared `State`, `Transition`, and `Automaton` behavior.
- Implemented sibling `DFA` and `NFA` machine models.
- Implemented `NFAParser` for states, accepting markers, epsilon transitions,
  structural validation, and malformed-input rejection.
- Implemented `DFAParser` with DFA-specific symbol, determinism, endpoint, and
  complete-transition validation.
- Added a DFA simulator that shows the state after each character and says accept or reject. Tests cover empty input, bad characters, and missing arrows.
- Added parser and automaton unit tests for valid and invalid definitions.
- Added `NFASimulator.epsilon_closure()` for traversing initial and
  post-transition epsilon paths, with tests for chains, branches, cycles, and
  undeclared states.
- Added documentation for the report outline, current status, and team
  contributions.

Still in development:

- Connecting the DFA simulator to the CLI and confirming the final output format.
- NFA simulation beyond epsilon-closure computation and active-thread trace
  output.
- Final interactive CLI and exact output contract.
- Instructor test execution, demonstration, final report, and submission
  packaging.

## Contributions

The GitHub issue list defines work areas but does not currently provide a
reliable completed-work assignment for every issue. The table below records
confirmed contributions and leaves unconfirmed work explicitly pending.

| Contributor | GitHub identity | Contributions |
| --- | --- | --- |
| Jon Bailey | `narutosramen-tech` | DFA class, DFA parser, DFA transition validation, parser and DFA tests, `NFASimulator.epsilon_closure()` and its tests, and related README/roadmap/report documentation. |
| Tolu Olatunbosun | `ToluO123` | DFA simulator and its focused tests. |
| Thomas Hrycenko | GitHub identity pending | Contributions and GitHub identity to be confirmed. |

The contribution table must be updated whenever a team member completes a
feature, test group, report section, demonstration task, or submission task.

## AI-assisted work

AI assistance has been used for planning, comments, evaluating test coverage,
documentation drafting, and review. Team members remain responsible for writing,
reviewing, testing, correcting, and accepting the project changes.

## Related planning issues

- Issue #31: create the report outline and contribution table.
- Issue #32: write algorithm explanations and worked examples.
- Issue #33: document AI-assisted contributions.
- Issue #35: finalize report and team metadata.


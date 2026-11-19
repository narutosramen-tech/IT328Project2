# IT328 Programming Project 2 Roadmap

## Assignment scope

Build a program that simulates both deterministic and nondeterministic finite
automata over the alphabet `{a,b}`. The input machine format is a comma-separated
list of state declarations followed by transitions, for example:

```text
q0f,q1,q2,q0-b->q0,q0-a->q1,q1-b->q1,q1-a->q2,q2-a->q2,q2-b->q2
```

The start state is always `q0`; an `f` suffix marks an accepting state. The
program must print the state (or states/threads) after each input character and
finish with `accept` or `reject`.

The assignment is due at 11:59 PM on December 6. The prompt does not specify a
year; confirm the course year before publishing the final report or schedule.

## Completed foundation import

The reusable Project1 foundation has been imported into this repository:

- The complete `regex/` package for transition-label expression objects.
- `State`, `Transition`, and `Automaton` in `automaton/`.
- Baseline `NFA` and `NFAParser` implementations.
- `DFAParser` implementation with DFA-specific label and determinism checks.
- Focused Project1 NFA tests as a starting point for adaptation.
- `AGENTS.md`, `.gitattributes`, and the Project2 roadmap.

This import is a starting point, not a completed assignment implementation.
The remaining work is to implement DFA and NFA simulation, preserve epsilon
transitions for NFAs, reject epsilon transitions for DFAs, ensure empty-set
transitions are not accepted as input, define the exact trace output, and
complete the CLI, tests, report, and demo.

## Reusable project conventions

- Follow `AGENTS.md` for Python style, validation, documentation, and AI
  contribution disclosure.
- Keep `.gitattributes` and the existing Python `.gitignore` unless the project
  needs a documented change.
- Reuse and adapt Project 1's `regex/` package for transition labels and
  expression operations rather than replacing it with ad hoc strings.
- Reuse and adapt the Project 1 automaton foundation: `State`, `Transition`,
  `Automaton`, `NFA`, and `NFAParser`. Remove or ignore GNFA/conversion modules
  that are unrelated to this assignment.
- Preserve the existing package/test structure where it helps. NFAs may use
  epsilon transitions; DFAs may not. The assignment does not use empty-set
  transitions, but the reusable regex empty-set object may remain available as
  long as the parser rejects it in machine input.
- Use only the standard library; do not use a library that constructs or runs
  DFAs/NFAs for us.
- Preserve a clear separation between parsing, machine models, simulation, CLI
  formatting, and tests.

## Architecture and CLI decisions

- Implement `DFA` and `NFA` as sibling concrete classes under `Automaton`.
  Although a DFA is mathematically a restricted NFA, separate classes make
  deterministic transition validation and NFA branching/epsilon behavior
  explicit.
- Keep parsing separate from simulation. Shared token and structural parsing
  helpers are encouraged, but DFA and NFA parsers must enforce their own label
  rules.
- Prefer separate `DFASimulator` and `NFASimulator` components for execution,
  trace output, and acceptance. The automaton classes should represent machine
  structure and invariants rather than own the interactive CLI.
- Replace Project1's GNFA/regex conversion menu with a two-option simulation
  menu:

  ```text
  Select a machine to run:
  1. DFA
  2. NFA
  ```

  After the selection, the CLI prompts separately for the machine definition
  and input string. The CLI, parsers, simulators, and output formatting should
  remain independently testable.

## Work plan

1. **Project setup and design — remaining**
   - Implement the sibling `DFA` model alongside the imported `NFA` model.
   - Implement the two-option DFA/NFA simulation menu and separate machine and
     input-string prompts.
   - Record the remaining assumptions about malformed input and exact output
     formatting.
   - Remove or ignore imported Project1 modules that are unrelated to this
     assignment, such as GNFA conversion code if it is added later.

2. **Adapt shared parser and validation — complete for machine parsers**
   - Parse state declarations, accepting markers, and `qX-symbol->qY`
     transitions.
   - Adapt `NFAParser` and shared automaton validation to allow NFA transitions
     labeled `a`, `b`, or epsilon; reject epsilon for DFA definitions; and
     reject empty-set transitions for all machine input.
   - Enforce required `q0`, declared endpoints, and useful duplicate/malformed-
     input errors.
   - Add tests for valid input and invalid structure.

3. **DFA simulation**
   - Represent one destination for each state/symbol pair.
   - Consume the string from left to right, printing the current state and
     character read at each step.
   - Accept exactly when the final state is accepting; definitions must not
     contain missing transitions.

4. **NFA simulation with epsilon transitions**
   - Represent zero or more destinations for each state/symbol pair.
   - Compute epsilon-closure before processing input and after each transition.
   - Maintain the active set of threads/states after each character.
   - Print every active thread in a deterministic order and accept when any
     final active state is accepting.

5. **CLI and output contract**
   - Implement the decided two-option menu: `1. DFA`, `2. NFA`.
   - Prompt separately for the machine definition and input string.
   - Keep normal output machine-readable and free of debug text.
   - Add examples matching the assignment’s required trace and final result.

6. **Testing and verification**
   - Test empty strings, accepting and rejecting paths, loops, complete DFA
     transitions, NFA branching, duplicate destinations, and invalid input.
   - Add integration tests for exact trace/output text.
   - Run the complete test suite and `git diff --check` before submission.

7. **Report and AI disclosure**
   - Document each team member’s contribution.
   - Explain the major algorithm steps with references to source files/functions.
   - Include at least one worked example for each problem.
   - Clearly identify AI-assisted portions of code and comments.

8. **Demo and submission packaging**
   - Run the instructor-provided test cases and capture a short demonstration.
   - Ensure the video and report list all team members.
   - Package one zip containing the final code and report; exclude caches and
     unrelated media.

## Definition of done

- Both simulators work on the instructor’s test cases and produce the required
  per-character trace plus `accept`/`reject`.
- Invalid input fails clearly without silently changing the machine.
- Tests, README usage instructions, report, AI disclosure, and demo materials
  are current and reproducible.
- Final submission is reviewed by the team before the December 6 deadline.

## Open questions to resolve

- What exact line format does the instructor expect for multiple NFA threads?
- DFA definitions must provide a transition for every state and symbol; no
  missing-transition runtime policy is needed.
- Will the instructor test the interactive prompts directly, or invoke a
  non-interactive CLI/API entry point? The default design remains interactive
  prompts with independently testable parser and simulator components.
- What year applies to the stated December 6 deadline?



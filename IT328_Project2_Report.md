# IT 328 Project 2 Report

## DFA and NFA Simulation

Team members: Jon Bailey, Thomas Hrycenko, Tolu Olatunbosun

This project implements two related programs for running finite automata over
the alphabet `{a,b}`. The first program simulates a deterministic finite
automaton (DFA), which has exactly one transition for each state and input
symbol. The second program simulates a nondeterministic finite automaton (NFA),
which may branch, may contain parallel transitions, and may use epsilon
transitions. Both programs read the machine definition in the project's
comma-separated format, process an input string from left to right, report the
state or active states after each character, and finish with `accept` or
`reject`.

## Team Member Contributions

Jon Bailey: Implemented the DFA class, DFA parser, DFA transition validation,
parser and DFA model tests, and the initial `NFASimulator.epsilon_closure()`
implementation with its tests. He also contributed related README, roadmap,
and report documentation.

Tolu Olatunbosun: Implemented the DFA simulator and its focused tests.

Thomas Hrycenko: Implemented the NFA Simulator and its focused tests.

<!-- TODO: Update this section after the remaining simulator, CLI, testing, and
report work is assigned and completed. Only confirmed contributions should be
listed in the final submission. -->

# Problem 1 DFA Simulation

## Algorithm Summary

The DFA program parses a machine definition into a `DFA` object, validates that
the definition contains the required states and exactly one `a` and one `b`
transition from every state, and then runs the input string with
`DFASimulator`. Because a DFA has one destination for each state and symbol,
the simulator maintains one current state. For each input character, it follows
the corresponding transition, records the new state and character, and then
accepts exactly when the final state is marked accepting.

## Step 1 Read and Validate the DFA

`DFAParser.parse()` in `automaton/dfa_parser.py` reads the comma-separated
state declarations and transitions. A declaration such as `q2f` creates state
`q2` and marks it accepting. The start state is always `q0`. A transition such
as `q0-a->q1` connects two previously declared states using the symbol `a`.

The DFA parser rejects epsilon transitions, empty-set transitions, malformed
tokens, duplicate states, undeclared transition endpoints, missing `q0`, and
duplicate transitions for the same state and symbol. The DFA model also checks
that every state has both required input transitions. This prevents the
simulator from encountering an undefined transition during normal execution.

## Step 2 Consume the Input String

`DFASimulator.simulate()` in `automaton/dfa_simulator.py` starts at the DFA's
`q0` state. It reads each character in order. For `a` or `b`, it finds the
matching transition from the current state and changes the current state to the
transition destination. The simulator records a trace entry containing the
destination state and the character just read. Any character outside `{a,b}`
causes a `ValueError` instead of silently changing the input.

## Step 3 Determine Acceptance

After all input characters have been processed, the simulator checks the
accepting marker on the current state. It appends `accept` if that state is
accepting and `reject` otherwise. The empty input is handled by checking the
accepting status of `q0` without processing any transitions.

## Worked Example for Problem 1

Consider this complete DFA:

```text
q0,q1f,q0-a->q1,q0-b->q0,q1-a->q1,q1-b->q0
```

The start state is `q0`, and `q1` is accepting. Run the input `ab`:

1. The first character is `a`. The transition `q0-a->q1` moves the machine to
   `q1`.
2. The second character is `b`. The transition `q1-b->q0` moves the machine
   back to `q0`.
3. The final state `q0` is not accepting, so the result is `reject`.

The simulator trace is represented as:

```text
q1 a
q0 b
reject
```

## Problem 1 Status

The DFA model, parser, simulator, and focused tests are present in the current
repository. The remaining work is to connect this simulator to the interactive
CLI and confirm the final user-facing output wording against the instructor's
requirements.

<!-- TODO: Replace the provisional trace presentation above with the exact
output required by the instructor after the CLI and output contract are
finalized. -->

# Problem 2 NFA Simulation

## Algorithm Summary

The NFA program parses a machine definition into an `NFA` object. An NFA may
have several destinations for the same state and symbol, and `e` denotes an
epsilon transition that consumes no input character. The simulator must track a
set of active states rather than one current state. It computes the epsilon
closure of the initial state before reading input, follows every matching
transition for each character, computes epsilon closure again, and accepts if
at least one final active state is accepting after the input is consumed.

## Step 1 Read and Validate the NFA

`NFAParser.parse()` in `automaton/nfa_parser.py` reads state declarations and
transitions from the same comma-separated format used for DFAs. A state such as
`q2f` is accepting, while `q0` is the required start state. NFA transitions
may be labeled `a`, `b`, or `e`.

The parser validates state names, duplicate declarations, transition syntax,
declared endpoints, the required start state, and unsupported transition
labels. Empty-set transitions are not part of the project input even though the
reusable regular-expression package contains an empty-set object.

## Step 2 Compute Epsilon Closure

`NFASimulator.epsilon_closure()` in `automaton/nfa_simulator.py` starts with a
set of supplied states and repeatedly follows epsilon transitions. Each newly
reached state is added to a visited set and examined once. The visited set is
important because epsilon transitions can branch or form cycles. The result
contains the original states and every state reachable through zero or more
epsilon transitions.

The current tests cover epsilon chains, branches, cycles, and rejection of a
state that does not belong to the NFA.

## Step 3 Process Each Input Character

For each input character, the completed simulator will inspect every state in
the current epsilon-closed active set. It will follow all transitions labeled
with that character, combine their destinations into the next active set, and
then compute epsilon closure on that set. The simulator must preserve all
possible paths instead of selecting only one destination.

<!-- TODO: Complete this section after the NFA character-transition algorithm
and active-thread trace format are implemented. Document the exact data flow
and the deterministic ordering used when active states are printed. -->

## Step 4 Determine Acceptance

After the last character, the completed simulator will inspect the final
epsilon-closed active set. The result is `accept` when any active state is
accepting. If no active state is accepting, the result is `reject`. For an
empty input string, acceptance is determined after computing the epsilon
closure of `q0`.

<!-- TODO: Verify and document this behavior with executable tests for empty
input, accepting epsilon paths, rejecting paths, branching paths, loops, and
parallel transitions. -->

## Worked Example for Problem 2

Consider this NFA:

```text
q0,q1,q2f,q0-e->q1,q1-a->q1,q1-b->q2
```

The initial active set is `{q0}`. Its epsilon closure is `{q0,q1}` because
`q0-e->q1` consumes no input. On input `a`, the NFA can remain at `q1` using
`q1-a->q1`; the epsilon closure of the resulting set is still `{q1}` along
with any states reachable from it by epsilon transitions. On input `b`, the
transition `q1-b->q2` reaches the accepting state `q2`, so the input `ab` is
accepted.

The final report should show the exact active-state trace produced by the
completed simulator.

<!-- TODO: Replace this provisional walkthrough with the actual trace and
acceptance output once NFASimulator.simulate() exists. Include an example that
demonstrates branching or parallel transitions as required by the assignment. -->

# Testing and Program Output

The project uses Python's `unittest` framework. Existing tests cover the DFA
model, DFA parser, DFA simulator, NFA model, NFA parser, epsilon closure, and
regular-expression behavior. The DFA simulator tests include acceptance,
rejection, empty input, invalid characters, and incomplete transition
functions. The NFA simulator tests currently focus on epsilon-closure chains,
branches, cycles, and undeclared states.

<!-- TODO: Run the complete test suite after the remaining implementation is
finished and record the confirmed test count and command output. -->

The final program must print machine-readable trace output without debug text.
It must report one DFA state after each input character and every active NFA
thread or state after each input character, followed by exactly `accept` or
`reject`.

<!-- TODO: Add exact DFA and NFA output examples after the CLI, trace formatter,
and instructor-required punctuation and ordering have been finalized. Add CLI
integration tests for menu selection, separate prompts, invalid input, and
dispatch to the correct simulator. -->

# AI Usage

AI was used as a development support tool throughout the project. It assisted
with planning, code comments, documentation drafting, identifying additional
test cases and edge cases, organizing implementation phases, and reviewing
readability and maintainability. The team remains responsible for designing,
reviewing, testing, correcting, and accepting the project's implementation.

AI assistance contributed to the implementation and refinement of the
automaton models, parsers, simulators, trace/output formatting, tests, and
project documentation. AI also helped draft and revise code comments and
identify edge cases. The team reviewed all AI-assisted material, made the
final design and implementation decisions, corrected issues, and remains
responsible for the submitted work and its results.

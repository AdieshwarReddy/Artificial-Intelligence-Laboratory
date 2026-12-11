# Experiment 9: First-Order Logic Representing Forward Chaining

## Aim

To implement Forward Chaining using First-Order
Logic in Python and demonstrate automatic
inference of new facts from existing facts
and inference rules.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Python standard library

No external Python libraries are required.

## Theory

Forward Chaining is a data-driven inference
mechanism used in Artificial Intelligence,
expert systems and knowledge-based systems.

It starts with available facts and applies
inference rules to generate new facts.

The process continues until:

- The required goal is established.
- No additional facts can be generated.

This implementation continues until a fixed
point is reached, allowing multiple queries
to be answered using the inferred facts.

## First-Order Logic

First-Order Logic represents knowledge using:

- Constants
- Variables
- Predicates
- Functions
- Logical connectives
- Quantifiers

This experiment implements a restricted,
function-free fragment of First-Order Logic
using positive definite Horn rules.

## Knowledge Base

A knowledge base is a collection of facts
and inference rules.

### Facts

Facts represent statements that are known
or assumed to be true.

Examples:

    American(West)
    Missile(M1)
    Owns(Nono, M1)
    Enemy(Nono, America)

### Rules

Rules represent relationships between facts.

Example:

    Missile(x) -> Weapon(x)

If an object is a missile, the rule allows
the system to infer that it is a weapon.

Variables in these rules are universally
quantified.

## Forward Chaining Components

### 1. Working Memory

Stores the currently known facts.

### 2. Rule Base

Stores the inference rules.

### 3. Inference Engine

Matches rule premises with known facts
and generates new conclusions.

### 4. Substitution

Replaces variables with matching constants.

### 5. Rule Firing

Applies a rule when all its premises
are satisfied.

### 6. Fixed Point

A state in which no additional facts
can be derived from the available rules.

## Generalized Modus Ponens

Generalized Modus Ponens is used to derive
conclusions in First-Order Logic.

Given:

    P1, P2, ..., Pn

And the rule:

    P1 AND P2 AND ... AND Pn -> Q

If a consistent substitution satisfies
all premises, the corresponding conclusion
Q can be inferred.

## Forward Chaining Process

    Initial Facts
          |
          v
    Match Rule Premises
          |
          v
    Find Variable Substitutions
          |
          v
    Fire Applicable Rules
          |
          v
    Generate New Facts
          |
          v
    Update Knowledge Base
          |
          v
    Repeat Until Fixed Point

## Case Study: Criminal Inference Problem

This is a classical educational example
of First-Order Logic inference.

The fictional knowledge base states that
an American who sells weapons to a hostile
nation is classified as a criminal.

The rules are simplified assumptions for
demonstrating logical inference, not a
representation of actual criminal law.

## Initial Facts

    American(West)

    Missile(M1)

    Owns(Nono, M1)

    Enemy(Nono, America)

## Inference Rules

### Rule 1: Criminal Rule

    American(x) AND Weapon(y)
    AND Sells(x, y, z) AND Hostile(z)
        -> Criminal(x)

### Rule 2: Weapon Rule

    Missile(x) -> Weapon(x)

### Rule 3: Hostile Nation Rule

    Enemy(x, America) -> Hostile(x)

### Rule 4: Missile Sale Rule

    Missile(x) AND Owns(Nono, x)
        -> Sells(West, x, Nono)

## Goal

Determine whether the knowledge base
entails the following query:

    Criminal(West)

## Dry Run

### Initial Knowledge Base

    American(West)
    Missile(M1)
    Owns(Nono, M1)
    Enemy(Nono, America)

Total initial facts:

    4

### Inference Round 1

Using Rule 2:

    Missile(M1) -> Weapon(M1)

New fact:

    Weapon(M1)

Using Rule 3:

    Enemy(Nono, America) -> Hostile(Nono)

New fact:

    Hostile(Nono)

Using Rule 4:

    Missile(M1) AND Owns(Nono, M1)
        -> Sells(West, M1, Nono)

New fact:

    Sells(West, M1, Nono)

Total facts after Round 1:

    7

### Inference Round 2

The premises of Rule 1 are now satisfied:

    American(West)
    Weapon(M1)
    Sells(West, M1, Nono)
    Hostile(Nono)

Substitution:

    x = West
    y = M1
    z = Nono

New fact:

    Criminal(West)

Total facts after Round 2:

    8

### Inference Round 3

No new facts are generated.

The algorithm reaches a fixed point.

## Final Conclusion

    Criminal(West)

The query is logically entailed by
the fictional knowledge base.

## Algorithm

1. Start.
2. Initialize the knowledge base.
3. Define inference rules.
4. Create a snapshot of the current facts.
5. Select an inference rule.
6. Match its premises against known facts.
7. Find consistent variable substitutions.
8. Apply substitutions to the conclusion.
9. Check whether the conclusion is new.
10. Record the new fact and its derivation.
11. Repeat for every applicable rule.
12. Add all newly derived facts.
13. Repeat until no new facts are generated.
14. Evaluate the requested query.
15. Display the inference trace.
16. Stop.

## Pseudocode

    FORWARD_CHAINING(Facts, Rules):

        repeat:

            NewFacts = empty set

            for Rule in Rules:

                for Substitution in Match(
                    Rule.Premises, Facts
                ):

                    Conclusion = Substitute(
                        Rule.Conclusion,
                        Substitution
                    )

                    if Conclusion not in Facts:

                        Add Conclusion to NewFacts

            if NewFacts is empty:

                return Facts

            Facts = Facts union NewFacts

## Forward Chaining vs Backward Chaining

| Feature | Forward Chaining | Backward Chaining |
|---------|------------------|-------------------|
| Approach | Data-driven | Goal-driven |
| Starting point | Known facts | Query |
| Direction | Facts to conclusions | Goal to premises |
| Execution | Applies matching rules | Searches supporting rules |
| Suitable for | Multiple conclusions | Specific queries |
| Limitation | May derive irrelevant facts | May repeat subgoals |

## Complexity Analysis

Let:

- F = Maximum number of known facts
- R = Number of inference rules
- B = Maximum number of premises per rule
- A = Maximum predicate arity
- I = Number of inference rounds

The naive premise-matching algorithm
may examine up to F^B combinations
for each rule.

For bounded-size terms and substitutions,
a simplified matching-time upper bound is:

    O(I * R * B * A * F^B)

Sorting, substitution copying and
derivation recording introduce additional
implementation overhead.

The algorithm stores the known facts,
rules, temporary matches and inference
history.

Its memory requirements depend on the
number and size of these structures.

## Termination

This implementation terminates because:

- It uses a finite set of constants.
- It does not introduce new function terms.
- Every rule conclusion variable occurs
  in a rule premise.
- Duplicate facts are not added.
- Only finitely many ground facts are possible.

General First-Order Logic inference is
not guaranteed to terminate.

## Soundness and Completeness

Forward Chaining is sound because newly
derived facts follow from satisfied rules.

For finite function-free definite Horn
knowledge bases, exhaustive forward chaining
is complete for entailed ground atomic queries.

This does not imply completeness for
arbitrary First-Order Logic formulas.

## Applications

- Expert systems
- Medical decision-support systems
- Business rule engines
- Knowledge-based systems
- Automated reasoning
- Network fault diagnosis
- Intelligent monitoring
- Knowledge graph reasoning
- Rule-based classification
- Decision-support systems

## Advantages

- Automatically derives new knowledge.
- Supports multiple queries.
- Provides explainable inference traces.
- Can process recursive rules.
- Prevents duplicate facts using sets.
- Terminates for finite function-free rule bases.

## Limitations

- May derive facts unrelated to the goal.
- Large rule bases can require substantial computation.
- Naive implementations repeatedly scan rules.
- Does not directly handle uncertain knowledge.
- This implementation does not support arbitrary
  negation, equality or nested function terms.

## Generated Output Files

- initial_facts.csv
- final_knowledge_base.csv
- inference_trace.csv
- round_summary.csv
- query_results.csv

## Result

Forward Chaining is implemented using
First-Order Logic and Python.

The inference engine derives new facts
by matching rule premises with known facts.

The classical fictional criminal inference
example demonstrates that Criminal(West)
is logically entailed by the knowledge base.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python Documentation:
   https://docs.python.org/3/

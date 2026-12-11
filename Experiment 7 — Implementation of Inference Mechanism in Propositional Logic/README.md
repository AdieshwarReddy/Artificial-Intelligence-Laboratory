# Experiment 7: Inference Mechanism in Propositional Logic

## Aim

To implement an inference mechanism in propositional
logic using Python and demonstrate logical reasoning,
truth tables, inference rules and knowledge-based
decision-making.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Python itertools module
- Python csv module

No external Python libraries are required.

## Theory

Propositional logic is a branch of mathematical
logic that represents knowledge using propositions
and logical connectives.

A proposition is a declarative statement that
has either a True or False truth value.

Propositional logic is widely used in Artificial
Intelligence for knowledge representation,
automated reasoning and decision-making.

## Examples of Propositions

- P: It is raining.
- Q: The ground is wet.
- R: The ground is slippery.

Each proposition can be either True or False.

## Logical Connectives

| Connective | Symbol | Meaning |
|------------|--------|---------|
| Negation | NOT | Logical complement |
| Conjunction | AND | Both propositions are true |
| Disjunction | OR | At least one proposition is true |
| Implication | -> | If P, then Q |
| Biconditional | <-> | Both have the same truth value |

## Negation

Negation reverses the truth value of a proposition.

| P | NOT P |
|---|-------|
| True | False |
| False | True |

## Conjunction

Conjunction is true only when both propositions
are true.

| P | Q | P AND Q |
|---|---|---------|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

## Disjunction

Disjunction is true when at least one
proposition is true.

| P | Q | P OR Q |
|---|---|--------|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

## Implication

An implication P -> Q is false only when
P is true and Q is false.

    P -> Q = NOT P OR Q

| P | Q | P -> Q |
|---|---|--------|
| True | True | True |
| True | False | False |
| False | True | True |
| False | False | True |

## Biconditional

A biconditional is true when both propositions
have the same truth value.

    P <-> Q

| P | Q | P <-> Q |
|---|---|---------|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | True |

## Knowledge Base

A Knowledge Base (KB) is a collection of facts
and logical sentences representing knowledge
about a particular domain.

Example:

    P
    P -> Q
    Q -> R

From these statements, Q and R can be inferred.

## Inference

Inference is the process of deriving logical
conclusions from existing facts and rules.

An inference mechanism determines whether
a conclusion follows from the knowledge base.

## Logical Entailment

A knowledge base entails a proposition if
the proposition is true in every model
in which the knowledge base is true.

Notation:

    KB |= Alpha

Where Alpha represents the query.

## Model

A model is an assignment of truth values
to propositional variables.

For N propositional variables, there are:

    2^N

possible truth assignments.

## Inference Rules

### 1. Modus Ponens

Given:

    P
    P -> Q

Conclusion:

    Q

Example:

    It is raining.
    If it is raining, the ground is wet.

Therefore:

    The ground is wet.

### 2. Modus Tollens

Given:

    P -> Q
    NOT Q

Conclusion:

    NOT P

### 3. Hypothetical Syllogism

Given:

    P -> Q
    Q -> R

Conclusion:

    P -> R

### 4. Disjunctive Syllogism

Given:

    P OR Q
    NOT P

Conclusion:

    Q

### 5. Conjunction Introduction

Given:

    P
    Q

Conclusion:

    P AND Q

### 6. Conjunction Elimination

Given:

    P AND Q

Conclusion:

    P

Alternatively, Q can also be inferred.

### 7. Resolution

Given:

    P OR Q
    NOT P OR R

Conclusion:

    Q OR R

Resolution is an important inference rule
used in automated theorem proving.

## Tautology

A tautology is a logical expression that
is true under every possible truth assignment.

Example:

    P OR NOT P

## Contradiction

A contradiction is a logical expression
that is false under every possible truth assignment.

Example:

    P AND NOT P

## Contingency

A contingency is a logical expression that
is true under some truth assignments and
false under others.

Example:

    P AND Q

## Satisfiability

A logical expression is satisfiable if
at least one truth assignment makes it true.

A knowledge base is satisfiable if at least
one model satisfies every sentence in it.

## Soundness

An inference mechanism is sound if every
conclusion it derives logically follows
from its premises.

## Completeness

An inference mechanism is complete if it
can derive every conclusion that logically
follows from its premises.

Truth-table entailment checking is sound
and complete for finite propositional logic.

## Truth Table Inference Algorithm

1. Start.
2. Define the knowledge base.
3. Define the query proposition.
4. Identify all propositional variables.
5. Generate every possible truth assignment.
6. Evaluate the knowledge base for each assignment.
7. Identify assignments satisfying the knowledge base.
8. Evaluate the query in every satisfying model.
9. If the query is true in every satisfying model,
   report that the query is entailed.
10. Otherwise, report that the query is not entailed.
11. Display a counterexample when available.
12. Stop.

## Pseudocode

    ENTAILS(KnowledgeBase, Query):

        Symbols = AllSymbols(KnowledgeBase, Query)

        for Model in AllTruthAssignments(Symbols):

            if KnowledgeBase is True in Model:

                if Query is False in Model:

                    return False

        return True

An inconsistent knowledge base has no satisfying
models and entails every formula in classical logic.

This implementation reports that condition
separately to avoid misleading conclusions.

## Example Knowledge Base

Let:

    P = It is raining.
    Q = The ground is wet.
    R = The ground is slippery.

Knowledge Base:

    P
    P -> Q
    Q -> R

Query:

    R

## Truth Table Verification

| P | Q | R | KB | Query R |
|---|---|---|----|---------|
| T | T | T | T | T |
| T | T | F | F | F |
| T | F | T | F | T |
| T | F | F | F | F |
| F | T | T | F | T |
| F | T | F | F | F |
| F | F | T | F | T |
| F | F | F | F | F |

Only one model satisfies the knowledge base.

In that model, R is true.

Therefore:

    KB |= R

The query is logically entailed.

## Counterexample

Consider:

    P -> Q
    Q

Query:

    P

A possible model is:

    P = False
    Q = True

Both premises are true, but the query is false.

Therefore, P is not logically entailed.

Inferring P from P -> Q and Q is the
fallacy of affirming the consequent.

## Complexity Analysis

Let:

- N = Number of propositional variables
- L = Total size of the logical expressions

The number of possible truth assignments is:

    2^N

Time Complexity:

    O(2^N * L)

The truth-table inference mechanism has
exponential time complexity.

This implementation processes models one
at a time rather than storing every model.

Working memory depends on the number of
variables, expression size and recursion depth.

## Applications

- Expert systems
- Automated theorem proving
- Knowledge-based systems
- Rule-based decision-making
- Intelligent agents
- Digital circuit verification
- Software verification
- Automated planning
- Logical reasoning

## Advantages

- Provides precise knowledge representation.
- Supports systematic reasoning.
- Can verify logical entailment.
- Can identify invalid conclusions.
- Can detect inconsistent knowledge bases.
- Truth-table inference is sound and complete.

## Limitations

- Cannot directly represent objects and relations.
- Does not support quantifiers.
- Truth-table enumeration is exponential.
- Large knowledge bases require more computation.
- Cannot directly represent uncertainty.

First-Order Logic provides more expressive
knowledge representation using predicates,
variables and quantifiers.

## Generated Output Files

- logical_connectives.csv
- knowledge_base_truth_table.csv
- inference_results.csv

## Result

An inference mechanism in propositional logic
is implemented using Python.

Logical connectives, truth tables, inference
rules, entailment and satisfiability are
demonstrated.

The example knowledge base entails that
the ground is slippery.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python itertools Documentation:
   https://docs.python.org/3/library/itertools.html

3. Python csv Documentation:
   https://docs.python.org/3/library/csv.html



Understanding propositional inference
Initial fact — PIt is raining

P → Q
Inferred fact — QThe ground is wet

Q → R
Final conclusion — RThe ground is slippery


KB entails R
Two applications of Modus Ponens derive the final conclusion.

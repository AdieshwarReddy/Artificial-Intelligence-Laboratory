# Experiment 7: Propositional Logic Inference - Output

## Experiment Configuration

| Parameter | Value |
|-----------|-------|
| Programming language | Python |
| Inference mechanism | Truth-table entailment |
| Knowledge representation | Propositional logic |
| Truth values | True and False |
| External dependencies | None |
| Model generation | itertools.product |

## Logical Connectives Truth Table

| P | Q | NOT P | P AND Q | P OR Q | P -> Q | P <-> Q |
|---|---|-------|---------|--------|--------|---------|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

## Experiment A: Inference Rule Verification

### Test Case 1: Modus Ponens

Premises:

    P
    P -> Q

Query:

    Q

Expected Result:

    Entailed: True
    Consistent: True
    Total Models: 4
    Satisfying Models: 1

### Test Case 2: Modus Tollens

Premises:

    P -> Q
    NOT Q

Query:

    NOT P

Expected Result:

    Entailed: True
    Consistent: True

### Test Case 3: Hypothetical Syllogism

Premises:

    P -> Q
    Q -> R

Query:

    P -> R

Expected Result:

    Entailed: True
    Consistent: True

### Test Case 4: Disjunctive Syllogism

Premises:

    P OR Q
    NOT P

Query:

    Q

Expected Result:

    Entailed: True
    Consistent: True

### Test Case 5: Conjunction Introduction

Premises:

    P
    Q

Query:

    P AND Q

Expected Result:

    Entailed: True
    Consistent: True

### Test Case 6: Conjunction Elimination

Premises:

    P AND Q

Query:

    P

Expected Result:

    Entailed: True
    Consistent: True

### Test Case 7: Resolution

Premises:

    P OR Q
    NOT P OR R

Query:

    Q OR R

Expected Result:

    Entailed: True
    Consistent: True

## Experiment B: Invalid Inference Patterns

### Test Case 8: Affirming the Consequent

Premises:

    P -> Q
    Q

Query:

    P

Expected Result:

    Entailed: False
    Consistent: True

Counterexample:

    P = False
    Q = True

Both premises are true, but the query is false.

Therefore, the inference is invalid.

### Test Case 9: Denying the Antecedent

Premises:

    P -> Q
    NOT P

Query:

    NOT Q

Expected Result:

    Entailed: False
    Consistent: True

Counterexample:

    P = False
    Q = True

The premises do not logically entail NOT Q.

## Experiment C: Inconsistent Knowledge Base

### Test Case 10

Premises:

    P
    NOT P

Query:

    Q

Expected Result:

    Total Models: 4
    Satisfying Models: 0
    Consistent: False
    Entailed: True

The knowledge base contains contradictory
statements and has no satisfying model.

In classical propositional logic, an
inconsistent knowledge base entails every
formula vacuously.

The program explicitly reports inconsistency
instead of presenting the query as a useful
knowledge-based conclusion.

## Experiment D: Logical Expression Classification

| Expression | Classification | Satisfiable |
|------------|----------------|-------------|
| P OR NOT P | Tautology | True |
| P AND NOT P | Contradiction | False |
| P AND Q | Contingency | True |
| P -> P | Tautology | True |
| P <-> Q | Contingency | True |

## Tautology Example

Expression:

    P OR NOT P

| P | NOT P | Result |
|---|-------|--------|
| T | F | T |
| F | T | T |

Expected Classification:

    Tautology

## Contradiction Example

Expression:

    P AND NOT P

| P | NOT P | Result |
|---|-------|--------|
| T | F | F |
| F | T | F |

Expected Classification:

    Contradiction

## Contingency Example

Expression:

    P AND Q

| P | Q | Result |
|---|---|--------|
| T | T | T |
| T | F | F |
| F | T | F |
| F | F | F |

Expected Classification:

    Contingency

## Experiment E: Knowledge-Based Reasoning

Propositions:

    P = It is raining.
    Q = The ground is wet.
    R = The ground is slippery.

Knowledge Base:

    P
    P -> Q
    Q -> R

Query:

    R

## Truth Table

| P | Q | R | KB | Query |
|---|---|---|----|-------|
| T | T | T | T | T |
| T | T | F | F | F |
| T | F | T | F | T |
| T | F | F | F | F |
| F | T | T | F | T |
| F | T | F | F | F |
| F | F | T | F | T |
| F | F | F | F | F |

## Logical Derivation

Step 1:

    P is given as a fact.

Step 2:

    P -> Q is given as a rule.

Step 3:

    Q is inferred using Modus Ponens.

Step 4:

    Q -> R is given as a rule.

Step 5:

    R is inferred using Modus Ponens.

Final Conclusion:

    The ground is slippery.

## Inference Summary

| Rule | Expected Entailment |
|------|---------------------|
| Modus Ponens | True |
| Modus Tollens | True |
| Hypothetical Syllogism | True |
| Disjunctive Syllogism | True |
| Conjunction Introduction | True |
| Conjunction Elimination | True |
| Resolution | True |
| Affirming the Consequent | False |
| Denying the Antecedent | False |
| Inconsistent KB | Vacuously True |
| Knowledge-Based Reasoning | True |

## Complexity Analysis

| Variables | Possible Models |
|-----------|-----------------|
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 5 | 32 |
| 10 | 1024 |
| 15 | 32768 |
| 20 | 1048576 |

Time complexity:

    O(2^N * L)

Where:

- N = Number of propositional variables
- L = Total size of logical expressions

## Generated Output Files

    outputs/
    ├── logical_connectives.csv
    ├── knowledge_base_truth_table.csv
    └── inference_results.csv

## Sample Logical Connectives CSV

    P,Q,NOT P,P AND Q,P OR Q,P -> Q,P <-> Q
    T,T,F,T,T,T,T
    T,F,F,F,T,F,F
    F,T,T,F,T,T,F
    F,F,T,F,F,T,T

## Built-In Assertions

The program contains eight assertions for:

1. False implication.
2. True implication.
3. Valid Modus Ponens.
4. Invalid affirming the consequent.
5. Inconsistent knowledge base detection.
6. Tautology classification.
7. Contradiction classification.
8. Contingency classification.

Expected result:

    All 8 built-in assertions passed.

## Observations

1. Propositional logic represents facts using
   Boolean truth values.

2. Logical connectives combine propositions.

3. Inference derives conclusions from premises.

4. Truth tables verify logical entailment.

5. Counterexamples demonstrate invalid inferences.

6. Inconsistent knowledge bases contain no
   satisfying models.

7. Tautologies are always true.

8. Contradictions are always false.

9. Contingencies are true in some models
   and false in others.

10. Truth-table inference has exponential
    computational complexity.

11. The example knowledge base entails R.

## Result

The inference mechanism in propositional logic
is implemented using Python.

Logical connectives, inference rules,
truth-table entailment, satisfiability and
knowledge-based reasoning are demonstrated.

## Verification Status

The expected truth tables and logical conclusions
are derived mathematically.

Actual Python execution, assertion results and
generated CSV files must be verified before
submission.

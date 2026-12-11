# Experiment 9: Forward Chaining - Output

## Experiment Configuration

| Parameter | Value |
|-----------|-------|
| Programming language | Python |
| Inference mechanism | Forward Chaining |
| Knowledge representation | First-Order Logic |
| Rule type | Definite Horn rules |
| Initial facts | 4 |
| Inference rules | 4 |
| External dependencies | None |

## Initial Knowledge Base

    American(West)
    Missile(M1)
    Owns(Nono, M1)
    Enemy(Nono, America)

## Inference Rules

### Rule 1

    American(x) AND Weapon(y)
    AND Sells(x, y, z) AND Hostile(z)
        -> Criminal(x)

### Rule 2

    Missile(x) -> Weapon(x)

### Rule 3

    Enemy(x, America) -> Hostile(x)

### Rule 4

    Missile(x) AND Owns(Nono, x)
        -> Sells(West, x, Nono)

## Goal

    Criminal(West)

## Inference Round 1

### Weapon Rule

Supporting Fact:

    Missile(M1)

Substitution:

    x = M1

Derived Fact:

    Weapon(M1)

### Hostile Nation Rule

Supporting Fact:

    Enemy(Nono, America)

Substitution:

    x = Nono

Derived Fact:

    Hostile(Nono)

### Missile Sale Rule

Supporting Facts:

    Missile(M1)
    Owns(Nono, M1)

Substitution:

    x = M1

Derived Fact:

    Sells(West, M1, Nono)

New Facts:

    3

Total Facts:

    7

## Inference Round 2

### Criminal Rule

Supporting Facts:

    American(West)
    Weapon(M1)
    Sells(West, M1, Nono)
    Hostile(Nono)

Substitution:

    x = West
    y = M1
    z = Nono

Derived Fact:

    Criminal(West)

New Facts:

    1

Total Facts:

    8

## Inference Round 3

New Facts:

    0

Total Facts:

    8

Expected Output:

    Fixed point reached.
    No additional facts can be derived.

## Inference Round Summary

| Round | New Facts | Total Facts |
|-------|-----------|-------------|
| Initial | 0 | 4 |
| 1 | 3 | 7 |
| 2 | 1 | 8 |
| 3 | 0 | 8 |

## Final Knowledge Base

| S.No | Fact | Source |
|------|------|--------|
| 1 | American(West) | Initial |
| 2 | Criminal(West) | Inferred |
| 3 | Enemy(Nono, America) | Initial |
| 4 | Hostile(Nono) | Inferred |
| 5 | Missile(M1) | Initial |
| 6 | Owns(Nono, M1) | Initial |
| 7 | Sells(West, M1, Nono) | Inferred |
| 8 | Weapon(M1) | Inferred |

## Goal Derivation

    Criminal(West)
    |
    |-- American(West)
    |
    |-- Weapon(M1)
    |   |
    |   |-- Missile(M1)
    |
    |-- Sells(West, M1, Nono)
    |   |
    |   |-- Missile(M1)
    |   |-- Owns(Nono, M1)
    |
    |-- Hostile(Nono)
        |
        |-- Enemy(Nono, America)

All leaf nodes are initial facts.

The remaining nodes are derived by
applying inference rules.

## Query Test Cases

### Test Case 1: Successful Ground Query

Input:

    Criminal(West)

Expected Output:

    Result: Entailed
    Number of Matches: 1

### Test Case 2: Variable Query

Input:

    Criminal(?x)

Expected Output:

    Result: Entailed
    ?x = West

### Test Case 3: Unsupported Query

Input:

    Criminal(Nono)

Expected Output:

    Result: Not entailed.

Failure to derive the query does not
prove its negation.

### Test Case 4: Weapon Query

Input:

    Weapon(M1)

Expected Output:

    Result: Entailed

### Test Case 5: Hostile Nation Query

Input:

    Hostile(?x)

Expected Output:

    ?x = Nono

### Test Case 6: Multiple Variable Query

Input:

    Sells(?x, ?y, ?z)

Expected Output:

    ?x = West
    ?y = M1
    ?z = Nono

### Test Case 7: Ownership Query

Input:

    Owns(?x, ?y)

Expected Output:

    ?x = Nono
    ?y = M1

### Test Case 8: Unknown Predicate

Input:

    Student(West)

Expected Output:

    Result: Not entailed.

### Test Case 9: Repeated Variable Conflict

Input:

    Sells(?x, ?x, ?z)

Expected Output:

    Result: Not entailed.

### Test Case 10: Invalid Query Syntax

Input:

    CriminalWest

Expected Output:

    Error: Use syntax such as Criminal(West).

### Test Case 11: Recursive Rule Inference

Initial Facts:

    Parent(A, B)
    Parent(B, C)
    Parent(C, D)

Rules:

    Parent(x, y) -> Ancestor(x, y)

    Parent(x, y) AND Ancestor(y, z)
        -> Ancestor(x, z)

Expected Derived Facts:

    Ancestor(A, B)
    Ancestor(A, C)
    Ancestor(A, D)
    Ancestor(B, C)
    Ancestor(B, D)
    Ancestor(C, D)

Expected Total Facts:

    9

This scenario is checked by the
built-in recursive inference test.

### Test Case 12: Cyclic Rule

Initial Fact:

    Known(A)

Rule:

    Known(x) -> Known(x)

Expected Result:

    Final Facts: 1

The algorithm terminates without
adding duplicate facts.

### Test Case 13: Exit

Input:

    exit

Expected Output:

    Program terminated.

## Query Summary

| Query | Entailed | Matches |
|-------|----------|---------|
| Criminal(West) | Yes | 1 |
| Criminal(?x) | Yes | 1 |
| Criminal(Nono) | No | 0 |
| Weapon(M1) | Yes | 1 |
| Hostile(?x) | Yes | 1 |
| Sells(?x, ?y, ?z) | Yes | 1 |

## Generated Output Files

    outputs/
    ├── initial_facts.csv
    ├── final_knowledge_base.csv
    ├── inference_trace.csv
    ├── round_summary.csv
    └── query_results.csv

## Sample Round Summary CSV

    round,new_facts,total_facts
    0,0,4
    1,3,7
    2,1,8
    3,0,8

## Built-In Assertions

The program contains twelve assertions
covering:

1. Weapon inference.
2. Hostile nation inference.
3. Missile sale inference.
4. Criminal inference.
5. Unsupported criminal query.
6. Final fact count.
7. Derived fact count.
8. Inference round counts.
9. Repeated variable conflict.
10. Variable query matching.
11. Recursive ancestor inference.
12. Cyclic rule termination.

Expected Output:

    All 12 built-in assertions passed.

## Final Experiment Summary

    Initial Facts: 4

    Inference Rules: 4

    Derived Facts: 4

    Final Facts: 8

    Productive Rounds: 2

    Goal Entailed: True

## Observations

1. Forward Chaining is a data-driven
   inference mechanism.

2. Inference begins with known facts.

3. Rules are applied when their premises
   are satisfied.

4. Variable bindings must remain consistent
   across all rule premises.

5. New facts are added to the knowledge base.

6. Duplicate facts are prevented using sets.

7. Recursive rules can derive indirect facts.

8. Cyclic rules do not cause infinite loops
   in this finite function-free implementation.

9. The algorithm terminates at a fixed point.

10. The example knowledge base entails
    Criminal(West).

11. The inference trace provides an explanation
    for derived conclusions.

12. The absence of a fact does not prove
    that the fact is false.

## Result

Forward Chaining using First-Order Logic
is implemented in Python.

The algorithm derives four additional facts
from four initial facts using four rules.

The goal Criminal(West) is logically
entailed by the fictional knowledge base.

## Verification Status

The expected facts, inference rounds and
logical conclusions are derived manually.

Actual Python execution, assertion results
and generated CSV files must be verified
before submission.

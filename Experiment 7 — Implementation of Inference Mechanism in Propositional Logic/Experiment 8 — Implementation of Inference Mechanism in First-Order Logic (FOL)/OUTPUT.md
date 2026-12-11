# Experiment 8: First-Order Logic Inference - Output

## Experiment Configuration

| Parameter | Value |
|-----------|-------|
| Programming language | Python |
| Knowledge representation | First-Order Logic |
| Inference mechanism | Generalized Modus Ponens |
| Rule representation | Definite Horn clauses |
| Initial facts | 7 |
| Inference rules | 5 |
| External dependencies | None |

## Experiment A: Unification

### Test Case 1: Variable and Constant

Input:

    Human(?x)
    Human(Socrates)

Expected Output:

    Unification: Successful
    Substitution: {'?x': 'Socrates'}

Unified Expression:

    Human(Socrates)

### Test Case 2: Multiple Variables

Input:

    Parent(?x, Sita)
    Parent(Ravi, ?y)

Expected Output:

    Unification: Successful

Substitution:

    ?x = Ravi
    ?y = Sita

Unified Expression:

    Parent(Ravi, Sita)

### Test Case 3: Different Constants

Input:

    Human(Socrates)
    Human(Plato)

Expected Output:

    Unification: Failed

### Test Case 4: Repeated Variable Conflict

Input:

    Parent(?x, ?x)
    Parent(Ravi, Sita)

Expected Output:

    Unification: Failed

The same variable cannot represent two
different constants simultaneously.

### Test Case 5: Predicate Mismatch

Input:

    Human(?x)
    Mortal(?x)

Expected Output:

    Unification: Failed

### Test Case 6: Argument Count Mismatch

Input:

    Human(?x)
    Human(Ravi, Sita)

Expected Output:

    Unification: Failed

## Experiment B: Initial Knowledge Base

| S.No | Fact |
|------|------|
| 1 | Human(Socrates) |
| 2 | Human(Plato) |
| 3 | Parent(Ravi, Sita) |
| 4 | Parent(Sita, Arjun) |
| 5 | Parent(Arjun, Meera) |
| 6 | Student(Arjun) |
| 7 | Studies(Arjun, AI) |

Total Initial Facts:

    7

## Experiment C: Inference Rules

### Rule 1

    Human(x) -> Mortal(x)

### Rule 2

    Parent(x, y) AND Parent(y, z)
        -> Grandparent(x, z)

### Rule 3

    Parent(x, y) -> Ancestor(x, y)

### Rule 4

    Parent(x, y) AND Ancestor(y, z)
        -> Ancestor(x, z)

### Rule 5

    Student(x) AND Studies(x, AI)
        -> AIStudent(x)

## Experiment D: Derived Facts

### Inference Round 1

Newly derived facts:

    Mortal(Plato)
    Mortal(Socrates)
    Grandparent(Ravi, Arjun)
    Grandparent(Sita, Meera)
    Ancestor(Arjun, Meera)
    Ancestor(Ravi, Sita)
    Ancestor(Sita, Arjun)
    AIStudent(Arjun)

New Facts:

    8

Total Facts:

    15

### Inference Round 2

Newly derived facts:

    Ancestor(Ravi, Arjun)
    Ancestor(Sita, Meera)

New Facts:

    2

Total Facts:

    17

### Inference Round 3

Newly derived fact:

    Ancestor(Ravi, Meera)

New Facts:

    1

Total Facts:

    18

### Inference Round 4

No new facts are generated.

The inference process terminates.

## Inference Round Summary

| Round | New Facts | Total Facts |
|-------|-----------|-------------|
| Initial | 0 | 7 |
| 1 | 8 | 15 |
| 2 | 2 | 17 |
| 3 | 1 | 18 |
| 4 | 0 | 18 |

## Experiment E: Query Processing

### Query 1

    Mortal(Socrates)

Expected Output:

    Result: Entailed
    Number of Matches: 1

### Query 2

    Mortal(?x)

Expected Output:

    ?x = Plato
    ?x = Socrates

Number of Matches:

    2

### Query 3

    Grandparent(Ravi, Arjun)

Expected Output:

    Result: Entailed

### Query 4

    Grandparent(?x, ?y)

Expected Output:

    ?x = Ravi, ?y = Arjun
    ?x = Sita, ?y = Meera

### Query 5

    Ancestor(Ravi, Meera)

Expected Output:

    Result: Entailed

### Query 6

    Ancestor(Ravi, ?x)

Expected Output:

    ?x = Arjun
    ?x = Meera
    ?x = Sita

Number of Matches:

    3

### Query 7

    AIStudent(Arjun)

Expected Output:

    Result: Entailed

### Query 8

    Mortal(Ravi)

Expected Output:

    Result: Not entailed by the knowledge base.

This result does not establish that Ravi
is not mortal. It only indicates that
the query cannot be derived from the
given facts and rules.

## Experiment F: Custom Queries

### Test Case 1

Input:

    Parent(?x, Meera)

Expected Output:

    ?x = Arjun

### Test Case 2

Input:

    Ancestor(?x, Meera)

Expected Output:

    ?x = Arjun
    ?x = Ravi
    ?x = Sita

### Test Case 3

Input:

    Human(?x)

Expected Output:

    ?x = Plato
    ?x = Socrates

### Test Case 4

Input:

    AIStudent(?x)

Expected Output:

    ?x = Arjun

### Test Case 5

Input:

    Ancestor(?x, ?x)

Expected Output:

    Result: Not entailed by the knowledge base.

### Test Case 6

Input:

    InvalidQuery

Expected Output:

    Error: Use predicate syntax such as Human(Socrates).

### Test Case 7

Input:

    exit

Expected Output:

    Program terminated.

## Query Summary

| Query | Entailed | Matches |
|-------|----------|---------|
| Mortal(Socrates) | Yes | 1 |
| Mortal(?x) | Yes | 2 |
| Grandparent(Ravi, Arjun) | Yes | 1 |
| Grandparent(?x, ?y) | Yes | 2 |
| Ancestor(Ravi, Meera) | Yes | 1 |
| Ancestor(Ravi, ?x) | Yes | 3 |
| AIStudent(Arjun) | Yes | 1 |
| Mortal(Ravi) | No | 0 |

## Final Experiment Summary

    Initial Facts: 7

    Inference Rules: 5

    Newly Derived Facts: 11

    Final Facts: 18

    Productive Inference Rounds: 3

## Generated Output Files

    outputs/
    ├── knowledge_base.csv
    ├── inference_trace.csv
    └── query_results.csv

## Built-In Assertions

The program includes twelve assertions
covering:

1. Successful variable substitution.
2. Different constant rejection.
3. Repeated variable conflict.
4. Predicate name mismatch.
5. Argument count mismatch.
6. Mortal inference.
7. Grandparent inference.
8. Recursive ancestor inference.
9. Unsupported query detection.
10. Final fact count.
11. Derived fact count.
12. Variable query matching.

Expected result:

    All 12 built-in assertions passed.

## Observations

1. First-Order Logic represents objects,
   properties and relationships.

2. Predicates describe properties and relations.

3. Variables allow general inference rules.

4. Unification identifies compatible substitutions.

5. Generalized Modus Ponens derives new facts.

6. Multiple premises require consistent bindings.

7. Recursive rules can derive indirect relationships.

8. Duplicate facts are prevented using sets.

9. The inference process terminates when
   no new facts can be generated.

10. Variable queries can return multiple bindings.

11. Failure to derive a fact does not establish
    that its negation is true.

12. The implemented function-free rule fragment
    is more restricted than general FOL.

## Result

An inference mechanism in First-Order Logic
is implemented using Python.

Unification, substitution, generalized
Modus Ponens and recursive rule inference
are demonstrated.

The example knowledge base expands from
seven initial facts to eighteen total facts.

## Verification Status

The expected facts, substitutions and
inference counts are derived logically.

Actual Python execution, assertion results
and generated CSV files must be verified
before submission.

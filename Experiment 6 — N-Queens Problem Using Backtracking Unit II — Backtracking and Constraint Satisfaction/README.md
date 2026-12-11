# Experiment 6: N-Queens Problem Using Backtracking

## Aim

To implement the N-Queens Problem using the
backtracking algorithm in Python and find valid
arrangements of N queens on an N x N chessboard.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Matplotlib
- Python standard library

## Theory

The N-Queens Problem is a classical problem
in Artificial Intelligence, combinatorial
optimization and constraint satisfaction.

The objective is to place N queens on an
N x N chessboard such that no two queens
attack each other.

A queen can attack another queen along:

- The same row
- The same column
- The same diagonal

Therefore, every queen must be placed in
a position satisfying all three constraints.

## Constraint Satisfaction Representation

The N-Queens Problem can be represented as:

    CSP = (X, D, C)

Where:

- X represents variables.
- D represents domains.
- C represents constraints.

### Variables

Each row represents a variable.

    X = {Q1, Q2, ..., QN}

### Domains

Each queen can occupy any column.

    D = {0, 1, 2, ..., N-1}

### Constraints

For queens placed in rows i and j:

    Qi != Qj

This prevents column conflicts.

    abs(Qi - Qj) != abs(i - j)

This prevents diagonal conflicts.

Row conflicts are automatically avoided
by placing exactly one queen in each row.

## Backtracking

Backtracking is a systematic search technique
that constructs a solution incrementally.

If a partial solution violates a constraint,
the algorithm rejects that choice and
returns to an earlier decision.

The algorithm then explores another choice.

## State Space

Each state represents a partial placement
of queens on the chessboard.

The initial state is an empty chessboard.

The goal state is a chessboard containing
N queens without any conflicts.

## Diagonal Representation

For a queen located at row r and column c:

Main diagonal identifier:

    r - c

Anti-diagonal identifier:

    r + c

Queens sharing the same diagonal identifier
attack each other.

Python sets are used to track occupied:

- Columns
- Main diagonals
- Anti-diagonals

This allows average constant-time
conflict checking.

## Example: Four Queens Problem

For N = 4, one valid arrangement is:

    . Q . .
    . . . Q
    Q . . .
    . . Q .

The corresponding column representation is:

    [1, 3, 0, 2]

Using one-based indexing:

    [2, 4, 1, 3]

## Second Valid Solution

    . . Q .
    Q . . .
    . . . Q
    . Q . .

Column representation:

    [2, 0, 3, 1]

There are exactly two solutions for N = 4.

## Algorithm

1. Start.
2. Read the number of queens N.
3. Initialize an empty chessboard.
4. Initialize occupied-column and diagonal sets.
5. Begin with the first row.
6. Iterate through the available columns.
7. Check whether the selected position is safe.
8. If safe, place a queen.
9. Record the occupied column and diagonals.
10. Recursively process the next row.
11. If all N queens are placed, record a solution.
12. Remove the previously placed queen.
13. Remove its column and diagonal identifiers.
14. Explore the remaining possible positions.
15. Display the valid solutions.
16. Stop.

## Pseudocode

    SOLVE_N_QUEENS(Row):

        if Row == N:

            Record Solution

            return

        for Column from 0 to N - 1:

            if Column is occupied:

                continue

            if Row - Column is occupied:

                continue

            if Row + Column is occupied:

                continue

            Place Queen

            Mark Column and Diagonals

            SOLVE_N_QUEENS(Row + 1)

            Remove Queen

            Unmark Column and Diagonals

## Successful Placement Sequence

For the first four-queens solution:

| Step | Row | Column | Action |
|------|-----|--------|--------|
| 1 | 0 | 1 | Place queen |
| 2 | 1 | 3 | Place queen |
| 3 | 2 | 0 | Place queen |
| 4 | 3 | 2 | Place queen |

This table shows the successful branch,
not every failed placement explored
during backtracking.

## Known Solution Counts

| N | Number of Solutions |
|---|---------------------|
| 1 | 1 |
| 2 | 0 |
| 3 | 0 |
| 4 | 2 |
| 5 | 10 |
| 6 | 4 |
| 7 | 40 |
| 8 | 92 |
| 9 | 352 |
| 10 | 724 |
| 11 | 2680 |
| 12 | 14200 |

Rotated and reflected arrangements are
counted separately.

## Complexity Analysis

Because no two queens may occupy the same
column, the number of complete candidate
permutations is at most N factorial.

The search tree has O(N!) nodes as an
upper bound.

This implementation scans N columns at
each nonterminal recursive call.

A conservative time complexity bound is:

    O(N * N!)

Conflict checking using Python sets takes
O(1) average time per candidate position.

Auxiliary space complexity:

    O(N)

This includes:

- Recursion stack
- Queen positions
- Occupied-column set
- Occupied-diagonal sets

If S solutions are stored, solution storage
requires:

    O(S * N)

## Backtracking vs Brute Force

| Feature | Brute Force | Backtracking |
|---------|-------------|--------------|
| Search | Enumerates candidates | Rejects invalid partial states |
| Constraint checking | May occur after full placement | During placement |
| Pruning | Limited or absent | Yes |
| Efficiency | Generally lower | Generally better |
| Worst-case complexity | Combinatorial | Combinatorial |

## Applications

- Constraint satisfaction
- Examination scheduling
- Resource allocation
- Puzzle solving
- Timetable generation
- Task assignment
- Combinatorial optimization
- Artificial Intelligence search

## Advantages

- Systematically explores possible solutions.
- Rejects invalid partial assignments early.
- Can enumerate all valid arrangements.
- Uses relatively little working memory.
- Supports efficient conflict checking.

## Limitations

- Factorial-scale worst-case search.
- Large chessboards require more computation.
- Storing every solution consumes memory.
- Recursive implementations have depth limits.

## Generated Output Files

- first_solution.png
- solutions.csv
- search_statistics.csv

## Result

The N-Queens Problem is implemented using
backtracking in Python.

The algorithm places queens while satisfying
row, column and diagonal constraints.

For N = 4, the expected number of valid
solutions is two.

For N = 8, the expected number of valid
solutions is ninety-two.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python Documentation:
   https://docs.python.org/3/

3. Matplotlib Documentation:
   https://matplotlib.org/stable/

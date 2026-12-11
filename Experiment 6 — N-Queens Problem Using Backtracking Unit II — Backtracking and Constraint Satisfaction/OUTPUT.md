# Experiment 6: N-Queens Problem - Output

## Experiment Configuration

| Parameter | Value |
|-----------|-------|
| Algorithm | Backtracking |
| Programming language | Python |
| Minimum board size | 1 |
| Maximum board size | 12 |
| Conflict checking | Python sets |
| Search strategy | Row-by-row DFS |

## Sample Input

    Enter your choice: 1

## Four Queens Problem

    N = 4

    Chessboard Size = 4 x 4

    Total Solutions = 2

## Solution 1

    . Q . .
    . . . Q
    Q . . .
    . . Q .

Column representation:

    [1, 3, 0, 2]

One-based queen coordinates:

| Queen | Row | Column |
|-------|-----|--------|
| Q1 | 1 | 2 |
| Q2 | 2 | 4 |
| Q3 | 3 | 1 |
| Q4 | 4 | 3 |

## Solution 2

    . . Q .
    Q . . .
    . . . Q
    . Q . .

Column representation:

    [2, 0, 3, 1]

One-based queen coordinates:

| Queen | Row | Column |
|-------|-----|--------|
| Q1 | 1 | 3 |
| Q2 | 2 | 1 |
| Q3 | 3 | 4 |
| Q4 | 4 | 2 |

## Constraint Verification

For Solution 1:

| Row | Column | Row - Column | Row + Column |
|-----|--------|--------------|--------------|
| 0 | 1 | -1 | 1 |
| 1 | 3 | -2 | 4 |
| 2 | 0 | 2 | 2 |
| 3 | 2 | 1 | 5 |

Observations:

- All row values are unique.
- All column values are unique.
- All main diagonal identifiers are unique.
- All anti-diagonal identifiers are unique.

Therefore, no two queens attack each other.

## Search Statistics for N = 4

| Metric | Expected Value |
|--------|----------------|
| Recursive calls | 17 |
| Positions checked | 60 |
| Conflicts rejected | 44 |
| Queens placed | 16 |
| Queens removed | 16 |
| Valid solutions | 2 |
| Execution time | Record after execution |

Queen removal includes undoing successful
placements to enumerate additional solutions.

## Eight Queens Problem

    Enter your choice: 2

Expected total solutions:

    92

First solution:

    Q . . . . . . .
    . . . . Q . . .
    . . . . . . . Q
    . . . . . Q . .
    . . Q . . . . .
    . . . . . . Q .
    . Q . . . . . .
    . . . Q . . . .

Column representation:

    [0, 4, 7, 5, 2, 6, 1, 3]

Expected verification:

    All Recorded Solutions Valid: True

    Known Solution Count: 92

    Solution Count Verified: True

## Solution Count Comparison

Select menu option 4.

Expected output:

| N | Computed | Expected | Verified |
|---|----------|----------|----------|
| 1 | 1 | 1 | True |
| 2 | 0 | 0 | True |
| 3 | 0 | 0 | True |
| 4 | 2 | 2 | True |
| 5 | 10 | 10 | True |
| 6 | 4 | 4 | True |
| 7 | 40 | 40 | True |
| 8 | 92 | 92 | True |

## Generated Output Files

    outputs/
    ├── first_solution.png
    ├── solutions.csv
    └── search_statistics.csv

The files describe the most recently
executed individual board-size experiment.

## Chessboard Visualization

![N-Queens Solution](outputs/first_solution.png)

The visualization becomes available after
executing a solvable board-size experiment
and uploading the generated image.

## Sample Solutions CSV for N = 4

    Solution_Number,Row_1,Row_2,Row_3,Row_4,Valid
    1,2,4,1,3,True
    2,3,1,4,2,True

CSV column positions use one-based indexing.

## Test Case 1: Single Queen

Input:

    N = 1

Expected Output:

    Q

    Total Solutions: 1

## Test Case 2: Two Queens

Input:

    N = 2

Expected Output:

    Total Solutions: 0

    No valid solution exists.

## Test Case 3: Three Queens

Input:

    N = 3

Expected Output:

    Total Solutions: 0

    No valid solution exists.

## Test Case 4: Four Queens

Input:

    N = 4

Expected Output:

    Total Solutions: 2

## Test Case 5: Five Queens

Input:

    N = 5

Expected Output:

    Total Solutions: 10

## Test Case 6: Six Queens

Input:

    N = 6

Expected Output:

    Total Solutions: 4

## Test Case 7: Seven Queens

Input:

    N = 7

Expected Output:

    Total Solutions: 40

## Test Case 8: Eight Queens

Input:

    N = 8

Expected Output:

    Total Solutions: 92

## Test Case 9: Invalid Board Size

Input:

    N = 0

Expected Output:

    Enter a number between 1 and 12.

## Test Case 10: Negative Board Size

Input:

    N = -4

Expected Output:

    Enter a number between 1 and 12.

## Test Case 11: Invalid Input Type

Input:

    N = abc

Expected Output:

    Enter a valid integer.

## Test Case 12: Column Conflict

Solution supplied to verify_solution():

    [0, 0, 2, 3]

Expected Result:

    False

## Test Case 13: Diagonal Conflict

Solution supplied to verify_solution():

    [0, 1, 2, 3]

Expected Result:

    False

## Test Case 14: Valid Solution

Solution supplied to verify_solution():

    [1, 3, 0, 2]

Expected Result:

    True

## Complexity Analysis

| Metric | Complexity |
|--------|------------|
| Search tree nodes | O(N!) |
| Conservative search time | O(N * N!) |
| Conflict checking | O(1) average |
| Working auxiliary space | O(N) |
| Stored solutions | O(S * N) |
| Independent solution verification | O(N^2) |

Where S represents the number of solutions.

The search time excludes visualization,
CSV generation and independent verification.

## Observations

1. N-Queens is a constraint satisfaction problem.
2. One queen is placed in each row.
3. Occupied columns prevent column conflicts.
4. Diagonal identifiers prevent diagonal conflicts.
5. Backtracking removes previous assignments.
6. Invalid partial arrangements are rejected early.
7. N = 2 and N = 3 have no valid solutions.
8. N = 4 has two valid solutions.
9. N = 8 has ninety-two valid solutions.
10. Search complexity increases rapidly with N.
11. Rotated and reflected solutions are counted
    as separate arrangements.
12. Independent verification checks every
    recorded solution.

## Result

The N-Queens Problem is implemented using
backtracking in Python.

All valid queen arrangements can be enumerated
while satisfying row, column and diagonal
constraints.

The expected solution counts are consistent
with known mathematical results.

## Verification Status

The sample boards and expected solution
counts are mathematically established.

Actual Python execution, execution times,
generated images and CSV files must be
verified before submission.

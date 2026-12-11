# Experiment 5: Graph Coloring Using CSP - Output

## Sample Input

    Enter your choice: 1
    Enter number of available colors: 3

## Graph Configuration

| Parameter | Value |
|-----------|-------|
| Number of vertices | 5 |
| Number of edges | 7 |
| Available colors | 3 |
| Graph type | Undirected |

## Adjacency List

| Vertex | Neighbors |
|--------|-----------|
| A | B, C |
| B | A, C, D |
| C | A, B, D, E |
| D | B, C, E |
| E | C, D |

## CSP Representation

Variables:

    X = {A, B, C, D, E}

Domains:

    D = {Red, Green, Blue}

Constraints:

    A != B
    A != C
    B != C
    B != D
    C != D
    C != E
    D != E

## Basic Backtracking Result

| Vertex | Color |
|--------|-------|
| A | Red |
| B | Green |
| C | Blue |
| D | Red |
| E | Green |

    Colors Used: 3
    Valid Coloring: True

## Optimized CSP Result

| Vertex | Color |
|--------|-------|
| A | Blue |
| B | Green |
| C | Red |
| D | Blue |
| E | Green |

    Colors Used: 3
    Valid Coloring: True

## Constraint Verification

Using the basic backtracking assignment:

| Edge | First Color | Second Color | Valid |
|------|-------------|--------------|-------|
| A-B | Red | Green | Yes |
| A-C | Red | Blue | Yes |
| B-C | Green | Blue | Yes |
| B-D | Green | Red | Yes |
| C-D | Blue | Red | Yes |
| C-E | Blue | Green | Yes |
| D-E | Red | Green | Yes |

All seven adjacency constraints are satisfied.

## Chromatic Number Search

| Number of Colors | Solution Exists |
|------------------|-----------------|
| 1 | No |
| 2 | No |
| 3 | Yes |

Therefore:

    Chromatic Number = 3

## Mathematical Verification

Vertices A, B and C form a triangle.

A triangle requires three different colors.

Therefore, the chromatic number is at least 3.

Since a valid three-color assignment exists,
the chromatic number is at most 3.

Hence:

    Chi(G) = 3

## Algorithm Comparison

| Metric | Basic | Optimized |
|--------|-------|-----------|
| Solution found | Yes | Yes |
| Colors used | 3 | 3 |
| Recursive calls | 6 | 6 |
| Assignments tried | 5 | 5 |
| Backtracks | 0 | 0 |
| Forward prunes | 0 | 0 |

These expected results are derived from the
specified graph and deterministic search order.

The small example does not demonstrate a
performance advantage for either method.

More difficult graphs may benefit from
MRV, LCV and forward checking.

## Generated Output Files

    outputs/
    ├── colored_graph.png
    ├── algorithm_comparison.csv
    └── color_assignment.csv

## Graph Visualization

![Colored Graph](outputs/colored_graph.png)

The image becomes available after executing
the program and uploading the generated file.

## Test Case 1: Example Graph with Three Colors

Input:

    Available Colors: 3

Expected Output:

    Solution Found: True
    Valid Coloring: True
    Chromatic Number: 3

## Test Case 2: Example Graph with Two Colors

Input:

    Available Colors: 2

Expected Output:

    No valid coloring exists
    with the available colors.

The separate chromatic number search
still finds that three colors are required.

## Test Case 3: Single Vertex

Graph:

    A: None

Expected Output:

    Chromatic Number: 1

## Test Case 4: Two Connected Vertices

Graph:

    A: B
    B: A

Expected Output:

    Chromatic Number: 2

## Test Case 5: Triangle Graph

Graph:

    A: B, C
    B: A, C
    C: A, B

Expected Output:

    Chromatic Number: 3

## Test Case 6: Square Graph

Graph:

    A: B, D
    B: A, C
    C: B, D
    D: A, C

Expected Output:

    Chromatic Number: 2

## Test Case 7: Complete Graph K4

Graph:

    A: B, C, D
    B: A, C, D
    C: A, B, D
    D: A, B, C

Expected Output:

    Chromatic Number: 4

## Test Case 8: Disconnected Graph

Graph:

    A: B
    B: A
    C: D
    D: C

Expected Output:

    Chromatic Number: 2

## Test Case 9: Graph Without Edges

Graph:

    A: None
    B: None
    C: None

Expected Output:

    Chromatic Number: 1

## Test Case 10: Star Graph

Graph:

    A: B, C, D
    B: A
    C: A
    D: A

Expected Output:

    Chromatic Number: 2

## Test Case 11: Odd Cycle

Graph:

    A: B, E
    B: A, C
    C: B, D
    D: C, E
    E: A, D

Expected Output:

    Chromatic Number: 3

## Test Case 12: Self-Loop

Input:

    Edge: A A

Expected Output:

    Self-loops are not allowed.

## Test Case 13: Duplicate Edge

Input:

    A B
    B A

Expected Output:

    Edge already exists.

## Test Case 14: Invalid Vertex

Input:

    Edge: A Z

Expected Output:

    Invalid vertex.

## Observations

1. Graph coloring is a constraint satisfaction problem.
2. Adjacent vertices must have different colors.
3. Backtracking systematically explores assignments.
4. MRV selects variables with fewer legal values.
5. The degree heuristic prioritizes constrained variables.
6. LCV preserves choices for neighboring variables.
7. Forward checking detects empty remaining domains.
8. Multiple valid color assignments may exist.
9. The chromatic number is the minimum required
   number of colors.
10. The example graph has a chromatic number of three.

## Result

Graph Coloring is implemented using basic
backtracking and optimized CSP techniques.

The example graph can be properly colored
using three colors.

The minimum required number of colors
is mathematically verified as three.

## Verification Status

Sample assignments and the chromatic number
are verified through mathematical reasoning.

Actual Python execution, search statistics,
generated images and CSV files must be
verified before submission.

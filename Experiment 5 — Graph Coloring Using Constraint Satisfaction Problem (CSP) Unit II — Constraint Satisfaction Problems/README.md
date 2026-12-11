# Experiment 5: Graph Coloring Using CSP

## Aim

To implement Graph Coloring using the Constraint
Satisfaction Problem (CSP) approach and backtracking
algorithm in Python.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- NetworkX
- Matplotlib

## Theory

Graph Coloring is the process of assigning colors
to the vertices of a graph such that no two adjacent
vertices have the same color.

Graph Coloring is a classical Constraint Satisfaction
Problem in Artificial Intelligence.

The objective is to find a valid assignment of
colors while satisfying all adjacency constraints.

## Constraint Satisfaction Problem

A Constraint Satisfaction Problem consists of:

    CSP = (X, D, C)

Where:

- X represents a set of variables.
- D represents the domains of variables.
- C represents a set of constraints.

A solution is a complete assignment of values
to variables that satisfies every constraint.

## Components of Graph Coloring CSP

### Variables

Each vertex represents a variable.

    X = {A, B, C, D, E}

### Domains

Each variable has a set of available colors.

    D = {Red, Green, Blue}

### Constraints

Adjacent vertices must have different colors.

For every edge (u, v):

    Color(u) != Color(v)

## Graph Representation

The graph is represented using an adjacency list.

Example:

    A: B, C
    B: A, C, D
    C: A, B, D, E
    D: B, C, E
    E: C, D

## Example Graph

        A
       / \
      B---C
       \ / \
        D---E

## Valid Color Assignment

| Vertex | Assigned Color |
|--------|----------------|
| A | Red |
| B | Green |
| C | Blue |
| D | Red |
| E | Green |

Every pair of adjacent vertices has different colors.

## Backtracking

Backtracking is a systematic search technique
that constructs a solution incrementally.

If a partial assignment violates a constraint
or cannot lead to a complete solution,
the algorithm returns to a previous assignment
and tries another available value.

## Backtracking in Graph Coloring

1. Select an uncolored vertex.
2. Select an available color.
3. Check whether the color satisfies all
   constraints involving assigned neighbors.
4. Assign the color if it is valid.
5. Recursively color the remaining vertices.
6. If the assignment fails, remove the color.
7. Try another available color.
8. Continue until a solution is found or
   all possible assignments are exhausted.

## CSP Heuristics

### Minimum Remaining Values (MRV)

MRV selects the unassigned variable with
the fewest currently legal values.

It attempts to identify difficult variables early.

### Degree Heuristic

When multiple variables have the same number
of remaining values, the degree heuristic
selects the variable having the greatest number
of unassigned neighbors.

### Least Constraining Value (LCV)

LCV prioritizes a value that eliminates
the fewest legal choices for neighboring
unassigned variables.

This can preserve flexibility during search.

### Forward Checking

Forward checking examines the remaining
domains of unassigned neighboring variables
after assigning a value.

If any remaining domain becomes empty,
the current assignment is rejected.

## Implementation

This experiment demonstrates:

1. Basic backtracking graph coloring.
2. MRV variable selection.
3. Degree heuristic tie-breaking.
4. Least Constraining Value ordering.
5. Forward checking.
6. Minimum color search.
7. Graph visualization.
8. Solution verification.

## Chromatic Number

The chromatic number of a graph is the minimum
number of colors required to properly color
its vertices.

It is represented as:

    Chi(G)

For the example graph:

    Chi(G) = 3

The graph contains a triangle, so at least
three colors are required.

A valid three-color assignment exists.

Therefore, its chromatic number is exactly three.

## Algorithm

1. Start.
2. Construct the graph.
3. Define the available colors.
4. Initialize an empty color assignment.
5. Select an unassigned vertex.
6. Determine its legal colors.
7. Assign a legal color.
8. Check the remaining domains.
9. Recursively color the remaining vertices.
10. If a conflict occurs, undo the assignment.
11. Try another available color.
12. If every vertex is colored, return the solution.
13. If all choices fail, report no solution.
14. Verify the resulting color assignment.
15. Display the colored graph.
16. Stop.

## Pseudocode

    GRAPH_COLORING(Graph, Colors, Assignment):

        if all vertices are assigned:

            return Assignment

        Vertex = SelectUnassignedVertex()

        for Color in AvailableColors(Vertex):

            if Color satisfies constraints:

                Assignment[Vertex] = Color

                if ForwardChecking succeeds:

                    Result = GRAPH_COLORING(
                        Graph,
                        Colors,
                        Assignment
                    )

                    if Result is successful:

                        return Result

                Remove Assignment[Vertex]

        return Failure

## Basic Backtracking Dry Run

Available colors:

    Red, Green, Blue

| Step | Vertex | Color | Status |
|------|--------|-------|--------|
| 1 | A | Red | Accepted |
| 2 | B | Red | Rejected |
| 3 | B | Green | Accepted |
| 4 | C | Red | Rejected |
| 5 | C | Green | Rejected |
| 6 | C | Blue | Accepted |
| 7 | D | Red | Accepted |
| 8 | E | Red | Rejected |
| 9 | E | Green | Accepted |

Final assignment:

    A = Red
    B = Green
    C = Blue
    D = Red
    E = Green

The optimized CSP implementation may produce
a different but equally valid color assignment.

## Complexity Analysis

Let:

- V = Number of vertices
- E = Number of edges
- K = Number of available colors

The maximum number of complete candidate
assignments is:

    K^V

Therefore, graph coloring using backtracking
has exponential worst-case search complexity.

Checking constraints and applying CSP heuristics
introduce additional computational overhead.

The assignment dictionary and recursion stack
require O(V) auxiliary space.

Graph storage requires:

    O(V + E)

The optimized implementation may temporarily
store legal-color lists and candidate values.

## Complexity of Graph Coloring

- Two-colorability can be determined in O(V + E)
  using a bipartite graph checking algorithm.
- The general decision problem of K-colorability
  is NP-complete for every fixed K >= 3.
- Finding the chromatic number is NP-hard.

## Applications

- Examination timetable scheduling
- Map coloring
- Register allocation in compilers
- Frequency assignment
- Resource allocation
- Task scheduling
- Sudoku solving
- Conflict-free scheduling
- Network optimization

## Advantages

- Produces valid assignments when solutions exist.
- Supports systematic constraint checking.
- Can reduce unnecessary search using heuristics.
- Can identify unsatisfiable assignments.
- Useful for practical scheduling problems.

## Limitations

- Exponential worst-case search complexity.
- Large graphs may require significant computation.
- Performance depends on variable ordering.
- Heuristics introduce additional overhead.
- Finding the minimum number of colors can be costly.

## Generated Output Files

- colored_graph.png
- algorithm_comparison.csv
- color_assignment.csv

## Result

Graph Coloring is implemented using the
Constraint Satisfaction Problem approach.

Basic backtracking and optimized CSP techniques
are used to assign colors without violating
adjacency constraints.

The example graph requires a minimum of
three colors.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. NetworkX Documentation:
   https://networkx.org/documentation/stable/

3. Matplotlib Documentation:
   https://matplotlib.org/stable/

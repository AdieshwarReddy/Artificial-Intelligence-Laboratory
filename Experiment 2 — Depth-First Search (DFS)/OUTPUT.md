# Experiment 2: Depth-First Search - Output

## Sample Graph

          A
         / \
        B   C
       / \   \
      D   E   F
           \ /
            G

## Sample Input

    Enter your choice: 1
    Enter starting vertex: A
    Enter destination vertex: C

## Adjacency List

| Vertex | Neighbors |
|--------|-----------|
| A | B, C |
| B | A, D, E |
| C | A, F |
| D | B |
| E | B, G |
| F | C, G |
| G | E, F |

## Recursive DFS Traversal

    A -> B -> D -> E -> G -> F -> C

## Iterative DFS Traversal

    A -> B -> D -> E -> G -> F -> C

## Total Visited Vertices

    7

## Parent Table

| Vertex | Parent |
|--------|--------|
| A | None |
| B | A |
| C | F |
| D | B |
| E | B |
| F | G |
| G | E |

## DFS Tree Path

    Source: A

    Destination: C

    Path: A -> B -> E -> G -> F -> C

    Path Length: 5 edges

## Execution Steps

| Step | Operation | Active Stack |
|------|-----------|--------------|
| 1 | Visit A | A |
| 2 | Visit B | A, B |
| 3 | Visit D | A, B, D |
| 4 | Backtrack D | A, B |
| 5 | Visit E | A, B, E |
| 6 | Visit G | A, B, E, G |
| 7 | Visit F | A, B, E, G, F |
| 8 | Visit C | A, B, E, G, F, C |
| 9 | Backtrack C | A, B, E, G, F |
| 10 | Backtrack F | A, B, E, G |
| 11 | Backtrack G | A, B, E |
| 12 | Backtrack E | A, B |
| 13 | Backtrack B | A |
| 14 | Backtrack A | Empty |

## Algorithm Comparison

| Property | Recursive DFS | Iterative DFS |
|----------|---------------|---------------|
| Traversal | A B D E G F C | A B D E G F C |
| Vertices visited | 7 | 7 |
| Path length to C | 5 | 5 |
| Time complexity | O(V + E) | O(V + E) |
| Auxiliary space | O(V) | O(V) |
| Stack type | Function call stack | Explicit stack |

## BFS and DFS Path Comparison

| Algorithm | Path from A to C | Length |
|-----------|------------------|--------|
| BFS | A -> C | 1 |
| DFS | A -> B -> E -> G -> F -> C | 5 |

DFS does not guarantee the shortest path.

## Test Case 1: Standard Traversal

Input:

    Source: A
    Destination: C

Expected Output:

    Traversal: A -> B -> D -> E -> G -> F -> C

    Path: A -> B -> E -> G -> F -> C

    Path Length: 5

## Test Case 2: Same Source and Destination

Input:

    Source: A
    Destination: A

Expected Output:

    Path: A

    Path Length: 0

## Test Case 3: Destination G

Input:

    Source: A
    Destination: G

Expected Output:

    Path: A -> B -> E -> G

    Path Length: 3

## Test Case 4: Invalid Source

Input:

    Source: Z

Expected Output:

    Invalid starting vertex.

## Test Case 5: Invalid Destination

Input:

    Source: A
    Destination: Z

Expected Output:

    Invalid destination vertex.

## Test Case 6: Disconnected Graph

Graph:

    A: B
    B: A
    C: D
    D: C

Input:

    Source: A
    Destination: D

Expected Output:

    Traversal: A -> B

    Total Visited Vertices: 2

    No path exists from A to D.

## Test Case 7: Single Vertex

Graph:

    A: None

Input:

    Source: A
    Destination: A

Expected Output:

    Traversal: A

    Path: A

    Path Length: 0

## Test Case 8: Cyclic Graph

Graph:

    A: B, C
    B: A, C
    C: A, B

Input:

    Source: A
    Destination: C

Expected Output:

    Traversal: A -> B -> C

    Path: A -> B -> C

    Path Length: 2

Each vertex is visited only once.

## Test Case 9: Directed Graph

Graph:

    A: B
    B: C
    C: None

Input:

    Source: A
    Destination: C

Expected Output:

    Traversal: A -> B -> C

    Path: A -> B -> C

    Path Length: 2

## Test Case 10: Unreachable Directed Path

Graph:

    A: B
    B: C
    C: None

Input:

    Source: C
    Destination: A

Expected Output:

    Traversal: C

    No path exists from C to A.

## Complexity Analysis

| Metric | Complexity |
|--------|------------|
| Recursive DFS time | O(V + E) |
| Iterative DFS time | O(V + E) |
| Auxiliary space | O(V) |
| Graph storage | O(V + E) |
| Path reconstruction | O(V) |

## Observations

1. DFS explores deeper branches before backtracking.
2. DFS can use recursion or an explicit stack.
3. A visited set prevents repeated exploration.
4. Parent tracking reconstructs DFS tree paths.
5. DFS does not guarantee shortest paths.
6. DFS supports directed and undirected graphs.
7. Neighbor order affects traversal.
8. Both implementations produce the same traversal
   when the neighbor order is identical.

## Result

Recursive and iterative DFS algorithms
are implemented using Python.

Graph traversal and DFS tree path
reconstruction are demonstrated.

## Verification Status

The outputs are expected results derived
from the algorithm.

Actual execution and test verification
are pending.

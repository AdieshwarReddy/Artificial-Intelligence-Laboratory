# Experiment 2: Depth-First Search (DFS)

## Aim

To implement the Depth-First Search (DFS) algorithm
using Python for graph traversal and path discovery.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Python standard library

## Theory

Depth-First Search is an uninformed search algorithm
that explores a graph by moving as deeply as possible
along a branch before backtracking.

DFS can be implemented using:

1. Recursion
2. An explicit stack

DFS follows the LIFO principle when implemented
using a stack.

LIFO stands for Last In, First Out.

## Artificial Intelligence Perspective

DFS explores the state space by expanding deeper
states before exploring alternative branches.

It does not use heuristic information.

Therefore, DFS is classified as an uninformed
search algorithm.

DFS is complete for finite graphs when repeated
states are handled correctly.

However, DFS is not generally optimal because
it does not guarantee the shortest path.

## Graph Representation

A graph is represented as:

    G = (V, E)

Where:

- V represents vertices.
- E represents edges.

This experiment uses an adjacency list
implemented using a Python dictionary.

## Example Graph

          A
         / \
        B   C
       / \   \
      D   E   F
           \ /
            G

## Adjacency List

    A: B, C
    B: A, D, E
    C: A, F
    D: B
    E: B, G
    F: C, G
    G: E, F

## DFS Traversal

Starting vertex: A

    A -> B -> D -> E -> G -> F -> C

The traversal order depends on the order
of neighbors in the adjacency list.

## Recursive DFS

Recursive DFS uses the function call stack.

The algorithm visits a vertex and recursively
explores each unvisited neighboring vertex.

When no unvisited neighbor remains,
the function returns to its previous call.

This process is called backtracking.

## Iterative DFS

Iterative DFS uses an explicit stack.

Vertices or traversal frames are pushed
onto and removed from the stack.

The stack allows the algorithm to explore
deeper vertices before returning to earlier ones.

This implementation uses iterator-based
stack frames to reproduce recursive DFS order.

## Visited Set

A visited set stores vertices that have
already been discovered.

It prevents repeated exploration and
infinite loops in cyclic graphs.

## Parent Tracking

The parent dictionary stores the predecessor
of each discovered vertex.

It can be used to reconstruct a DFS tree path
from the starting vertex to a destination.

The resulting path is not necessarily shortest.

## Algorithm: Recursive DFS

1. Start.
2. Construct the graph.
3. Select the starting vertex.
4. Initialize the visited set.
5. Mark the current vertex as visited.
6. Add it to the traversal order.
7. Examine each adjacent vertex.
8. If a neighbor is unvisited:
   - Record its parent.
   - Recursively visit the neighbor.
9. Backtrack when no unvisited neighbor remains.
10. Display the traversal order.
11. Stop.

## Pseudocode

    DFS(Graph, Vertex, Visited):

        Visited.add(Vertex)

        print Vertex

        for Neighbor in Graph[Vertex]:

            if Neighbor not in Visited:

                DFS(Graph, Neighbor, Visited)

## Algorithm: Iterative DFS

1. Initialize an empty stack.
2. Mark the source as visited.
3. Push the source and its neighbor iterator.
4. Examine the top stack frame.
5. Select its next unvisited neighbor.
6. Mark the neighbor as visited.
7. Record its parent.
8. Push the neighbor and its iterator.
9. Pop completed frames to backtrack.
10. Repeat until the stack becomes empty.

## Dry Run

| Step | Vertex Visited | Traversal |
|------|----------------|-----------|
| 1 | A | A |
| 2 | B | A, B |
| 3 | D | A, B, D |
| 4 | E | A, B, D, E |
| 5 | G | A, B, D, E, G |
| 6 | F | A, B, D, E, G, F |
| 7 | C | A, B, D, E, G, F, C |

## DFS Tree Path

Source: A

Destination: C

DFS tree path:

    A -> B -> E -> G -> F -> C

Path length:

    5 edges

However, the shortest path is:

    A -> C

This demonstrates that DFS does not
guarantee a shortest path.

## Complexity Analysis

For adjacency-list representation:

Time Complexity:

    O(V + E)

Each reachable vertex is visited once,
and each adjacency entry is examined once.

Auxiliary Space Complexity:

    O(V)

The visited set, parent dictionary and
recursion or explicit stack may contain
up to V vertices or frames.

Graph Storage:

    O(V + E)

For adjacency-matrix representation:

    O(V^2)

## BFS vs DFS

| Feature | BFS | DFS |
|---------|-----|-----|
| Search type | Uninformed | Uninformed |
| Data structure | Queue | Stack |
| Principle | FIFO | LIFO |
| Exploration | Level by level | Depth first |
| Shortest unweighted path | Guaranteed | Not guaranteed |
| Complete on finite graphs | Yes | Yes |
| Time complexity | O(V + E) | O(V + E) |
| Auxiliary space | O(V) | O(V) |

## Applications

- Maze solving
- Path discovery
- Cycle detection
- Topological sorting
- Connected component detection
- Puzzle solving
- Backtracking algorithms
- Dependency analysis
- State-space exploration

## Advantages

- Simple recursive implementation.
- Explores deep branches systematically.
- Useful for backtracking problems.
- Can identify reachable vertices.
- Does not require heuristic information.

## Limitations

- Does not guarantee the shortest path.
- Recursive DFS may exceed Python's recursion limit.
- May explore unnecessary deep branches.
- Infinite state spaces require additional controls.
- Traversal depends on neighbor ordering.

## Result

Recursive and iterative Depth-First Search
algorithms are implemented using Python.

The algorithms traverse reachable vertices
and reconstruct a path using parent tracking.

## References

1. Artificial Intelligence: A Modern Approach.
2. Python Documentation:
   https://docs.python.org/3/

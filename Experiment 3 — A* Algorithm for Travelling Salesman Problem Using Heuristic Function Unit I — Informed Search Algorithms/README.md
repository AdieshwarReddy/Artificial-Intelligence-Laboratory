# Experiment 3: A* Algorithm for Travelling Salesman Problem

## Aim

To implement the A* search algorithm using a heuristic
function to solve the Travelling Salesman Problem (TSP)
and determine a minimum-cost tour.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- heapq module
- functools module

## Theory

A* is an informed search algorithm that combines
the actual cost of reaching a state with an estimated
cost of reaching the goal.

It selects states using the evaluation function:

    f(n) = g(n) + h(n)

Where:

- g(n): Actual cost from the initial state to state n.
- h(n): Estimated remaining cost to reach the goal.
- f(n): Estimated total cost of the solution.

A* uses a priority queue to expand the state
having the smallest evaluation value.

## Travelling Salesman Problem

The Travelling Salesman Problem involves finding
a minimum-cost tour that:

1. Starts from a selected city.
2. Visits every other city exactly once.
3. Returns to the starting city.
4. Minimizes the total travelling cost.

TSP is a classical combinatorial optimization problem.

The optimization version of TSP is NP-hard.

## Example Distance Matrix

| City | A | B | C | D |
|------|---|---|---|---|
| A | 0 | 10 | 15 | 20 |
| B | 10 | 0 | 35 | 25 |
| C | 15 | 35 | 0 | 30 |
| D | 20 | 25 | 30 | 0 |

The distance matrix is symmetric.

This means that the travelling cost from city A
to city B is equal to the cost from B to A.

## State Representation

Each search state contains:

- Current city
- Set of visited cities
- Current travelling cost
- Path followed so far

A bitmask represents the visited cities.

For four cities:

    0001 = Only city A visited
    0011 = Cities A and B visited
    1111 = All cities visited

## Initial State

The salesman starts from the selected city.

    Current city = A
    Visited cities = {A}
    Actual cost = 0

## Goal State

The goal is reached when every city has been
visited and the salesman has returned to
the starting city.

## Heuristic Function

This experiment uses a Minimum Spanning Tree
(MST) based heuristic.

For a non-empty set of unvisited cities:

    h(n) = MST(U)
           + min_distance(current, U)
           + min_distance(U, start)

Where:

- U represents the set of unvisited cities.
- MST(U) is the minimum spanning tree cost
  connecting the unvisited cities.
- min_distance(current, U) is the minimum cost
  of reaching an unvisited city.
- min_distance(U, start) is the minimum cost
  of returning from an unvisited city to the start.

When all cities have been visited:

    h(n) = distance(current, start)

After returning to the starting city:

    h(n) = 0

## Minimum Spanning Tree

A minimum spanning tree connects all vertices
of a connected weighted undirected graph
with minimum total edge weight and no cycles.

This implementation uses Prim's algorithm
to calculate the MST cost.

## Admissible Heuristic

A heuristic is admissible when it never
overestimates the true remaining minimum cost.

The MST-based heuristic provides a lower bound
for the remaining tour cost in a complete,
symmetric graph with non-negative edge costs.

Any valid remaining tour must connect the
unvisited cities, reach them from the current
city and eventually return to the start.

Therefore, the heuristic does not overestimate
the minimum remaining tour cost.

## Priority Queue

A priority queue stores search states according
to their evaluation values.

The Python heapq module provides a min-heap.

The state with the smallest f(n) value
is removed first.

## Algorithm

1. Start.
2. Construct the distance matrix.
3. Select the starting city.
4. Initialize the visited-city bitmask.
5. Calculate the initial heuristic value.
6. Insert the initial state into the priority queue.
7. Remove the state with the minimum f(n).
8. Check whether the goal state is reached.
9. If not, generate valid successor states.
10. Calculate g(n), h(n) and f(n) for each successor.
11. Store improved states in the priority queue.
12. After visiting all cities, generate a return
    transition to the starting city.
13. Continue until the minimum-cost goal is removed.
14. Display the optimal tour and total cost.
15. Stop.

## Pseudocode

    A_STAR_TSP(Graph, Start):

        InitialState = (Start, {Start})

        g(InitialState) = 0

        f(InitialState) = h(InitialState)

        Insert InitialState into PriorityQueue

        while PriorityQueue is not empty:

            State = RemoveMinimum()

            if State is outdated:

                continue

            if State is Goal:

                return Path, Cost

            for each valid Successor:

                NewCost = g(State) + TransitionCost

                if NewCost improves best known cost:

                    g(Successor) = NewCost

                    h(Successor) = Heuristic(Successor)

                    f(Successor) =
                        g(Successor) + h(Successor)

                    Insert Successor into PriorityQueue

        return NoSolution

## Sample Heuristic Calculation

Starting city: A

Unvisited cities:

    B, C, D

Minimum spanning tree among B, C and D:

    B -> D = 25
    D -> C = 30

    MST cost = 55

Minimum cost from A to an unvisited city:

    min(10, 15, 20) = 10

Minimum return cost to A:

    min(10, 15, 20) = 10

Therefore:

    h(A) = 55 + 10 + 10

    h(A) = 75

Since the initial actual cost is zero:

    f(A) = 0 + 75 = 75

## Optimal Tour

One optimal tour is:

    A -> B -> D -> C -> A

Total cost:

    A -> B = 10
    B -> D = 25
    D -> C = 30
    C -> A = 15

    Total = 10 + 25 + 30 + 15

    Minimum Cost = 80

The reverse tour has the same cost.

## Complexity Analysis

Let N represent the number of cities.

A state is identified by its current city
and visited-city bitmask.

Number of possible distinct states:

    O(N * 2^N)

Number of possible state transitions:

    O(N^2 * 2^N)

The MST heuristic introduces additional
computational overhead.

MST costs are cached for previously
encountered unvisited-city subsets.

The priority queue, state records,
path storage and heuristic cache
require exponential worst-case memory.

A* can reduce practical exploration using
an informative heuristic, but it does not
eliminate the exponential difficulty of TSP.

## A* vs Uniform Cost Search

| Feature | A* | Uniform Cost Search |
|---------|----|---------------------|
| Evaluation | g(n) + h(n) | g(n) |
| Heuristic | Required for guidance | Not used |
| Search type | Informed | Uninformed |
| Optimality | Under appropriate conditions | Non-negative costs |
| Priority queue | Yes | Yes |

## Applications

- Vehicle routing
- Delivery route optimization
- Logistics and transportation
- Robot path planning
- Manufacturing optimization
- Circuit board manufacturing
- Warehouse automation
- Tour planning

## Advantages

- Uses heuristic information.
- Prioritizes promising search states.
- Can find an optimal tour.
- Avoids retaining inferior costs for equivalent states.
- Supports systematic state-space exploration.

## Limitations

- Exponential worst-case complexity.
- High memory requirements for large instances.
- Performance depends on heuristic quality.
- Heuristic calculation introduces overhead.
- This implementation supports symmetric,
  complete graphs with non-negative costs.

## Result

The A* search algorithm is implemented using
an MST-based heuristic to solve the Travelling
Salesman Problem.

For the example distance matrix, the expected
minimum travelling cost is 80 units.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python heapq Documentation:
   https://docs.python.org/3/library/heapq.html

3. Python functools Documentation:
   https://docs.python.org/3/library/functools.html

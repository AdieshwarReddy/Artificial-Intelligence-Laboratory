# Experiment 3: A* Travelling Salesman Problem - Output

## Sample Input

    Enter your choice: 1
    Enter starting city: A

## Distance Matrix

| City | A | B | C | D |
|------|---|---|---|---|
| A | 0 | 10 | 15 | 20 |
| B | 10 | 0 | 35 | 25 |
| C | 15 | 35 | 0 | 30 |
| D | 20 | 25 | 30 | 0 |

## Initial Heuristic Calculation

Unvisited cities:

    B, C, D

Minimum spanning tree:

    B -> D = 25
    D -> C = 30

    MST cost = 55

Minimum entry cost:

    10

Minimum return cost:

    10

Initial heuristic:

    h(A) = 55 + 10 + 10

    h(A) = 75

## Initial Successor Evaluation

| Partial Path | g(n) | h(n) | f(n) |
|--------------|------|------|------|
| A -> B | 10 | 70 | 80 |
| A -> C | 15 | 65 | 80 |
| A -> D | 20 | 70 | 90 |

The A* algorithm prioritizes states with
the smallest evaluation value.

## Optimal Tour

    A -> B -> D -> C -> A

## Travelling Cost Calculation

| Source | Destination | Cost |
|--------|-------------|------|
| A | B | 10 |
| B | D | 25 |
| D | C | 30 |
| C | A | 15 |
| Total | | 80 |

## Minimum Travelling Cost

    80 units

## Exhaustive Tour Comparison

For four cities and a fixed starting city,
there are six possible ordered tours.

| Tour | Total Cost |
|------|------------|
| A -> B -> C -> D -> A | 95 |
| A -> B -> D -> C -> A | 80 |
| A -> C -> B -> D -> A | 95 |
| A -> C -> D -> B -> A | 80 |
| A -> D -> B -> C -> A | 95 |
| A -> D -> C -> B -> A | 95 |

The minimum possible tour cost is 80.

Two equivalent optimal tours exist because
the distance matrix is symmetric.

## Test Case 1: Standard Four-City Graph

Input:

    Starting City: A

Expected Output:

    Optimal Tour: A -> B -> D -> C -> A

    Minimum Cost: 80

## Test Case 2: Different Starting City

Input:

    Starting City: B

Expected Minimum Cost:

    80

One optimal tour:

    B -> A -> C -> D -> B

## Test Case 3: Two Cities

Distance Matrix:

    0  10
    10  0

Starting City:

    A

Expected Output:

    A -> B -> A

    Minimum Cost: 20

## Test Case 4: Three Cities

Distance Matrix:

    0  10  15
    10  0  20
    15  20  0

Expected Minimum Cost:

    45

One optimal tour:

    A -> B -> C -> A

## Test Case 5: Equal Distances

Distance Matrix:

    0  10  10  10
    10  0  10  10
    10  10  0  10
    10  10  10  0

Expected Minimum Cost:

    40

Every valid tour has the same cost.

## Test Case 6: Zero-Cost Edges

Distance Matrix:

    0  0  5
    0  0  3
    5  3  0

Expected Minimum Cost:

    8

## Test Case 7: Invalid Starting City

Input:

    Starting City: Z

Expected Output:

    Invalid starting city.

## Test Case 8: Negative Distance

Input:

    Distance: -10

Expected Output:

    Distance cannot be negative.

## Test Case 9: Invalid Number of Cities

Input:

    Number of Cities: 1

Expected Output:

    Enter a value between 2 and 12.

## Test Case 10: Asymmetric Matrix

Matrix supplied directly to a_star_tsp():

    0  10
    20  0

Expected Result:

    ValueError:
    Distance matrix must be symmetric.

## Search Statistics

| Metric | Value |
|--------|-------|
| Number of cities | 4 |
| Initial heuristic | 75 |
| Optimal tour cost | 80 |
| Generated states | Record after execution |
| Expanded states | Record after execution |
| Valid tour | Expected True |
| Cost verified | Expected True |

## Observations

1. A* combines actual cost and heuristic cost.
2. A priority queue selects promising states.
3. The MST heuristic provides a lower bound.
4. Bitmasks represent visited-city subsets.
5. Equivalent states retain the best known cost.
6. Every city is visited exactly once before returning.
7. The minimum tour cost is 80 for the sample matrix.
8. Multiple optimal tours may exist.
9. Large TSP instances require significant resources.

## Result

The A* search algorithm with an MST-based
heuristic is implemented for solving the
Travelling Salesman Problem.

The expected minimum tour cost for the
sample distance matrix is 80 units.

## Verification Status

The sample minimum cost is verified
mathematically by enumerating all six tours.

Actual Python program execution and
test-case verification are pending.

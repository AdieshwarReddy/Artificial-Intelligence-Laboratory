# Experiment 4: Hill Climbing Algorithm

## Aim

To implement the Hill Climbing algorithm using Python
and demonstrate local search for solving an
optimization problem.

## Software Requirements

- Python 3.x
- Visual Studio Code or any Python IDE
- Matplotlib
- Python random module

## Theory

Hill Climbing is a heuristic-based local search
algorithm used to solve optimization problems.

It starts with an initial state and repeatedly moves
to a neighboring state that improves the objective
function.

The algorithm terminates when no neighboring state
provides a better solution.

Hill Climbing is similar to climbing a hill where
each step moves toward a higher elevation.

## Artificial Intelligence Perspective

Hill Climbing is a local search algorithm because
it focuses on the current state and its neighboring
states instead of maintaining complete search paths.

It is useful when the final solution is important
but the path taken to reach the solution is not.

## Objective Function

An objective function measures the quality
of a candidate solution.

For this experiment, the objective function is:

    f(x) = -x^2 + 10x + 25

The objective is to maximize f(x).

Search domain:

    -10 <= x <= 20

Step size:

    1

## Mathematical Solution

Given:

    f(x) = -x^2 + 10x + 25

Differentiating:

    f'(x) = -2x + 10

At the stationary point:

    -2x + 10 = 0

    x = 5

Second derivative:

    f''(x) = -2

Since the second derivative is negative,
x = 5 is a maximum.

Substituting x = 5:

    f(5) = -(5^2) + 10(5) + 25

    f(5) = -25 + 50 + 25

    f(5) = 50

Therefore:

    Optimal Solution: x = 5
    Maximum Value: 50

## Important Terminology

### Current State

The candidate solution currently being evaluated.

### Neighboring State

A state obtained by making a small modification
to the current state.

For the one-dimensional problem:

    Left Neighbor = x - 1

    Right Neighbor = x + 1

### Objective Value

The numerical value used to compare solutions.

### Global Maximum

The state with the highest objective value
across the entire search space.

### Local Maximum

A state whose objective value is greater than
or equal to the values of its neighboring states.

A local maximum is not necessarily the global maximum.

### Plateau

A region containing neighboring states with
identical objective values.

### Ridge

A region where improvement may require a
combination of moves not directly available
in the current neighborhood.

## Types of Hill Climbing

### 1. Simple Hill Climbing

Examines neighboring states and moves to the
first state that improves the objective value.

### 2. Steepest-Ascent Hill Climbing

Examines all available neighboring states
and selects the one with the greatest improvement.

### 3. Stochastic Hill Climbing

Randomly selects among improving neighboring states.

### 4. Random-Restart Hill Climbing

Runs Hill Climbing multiple times from different
initial states and retains the best solution found.

This technique can reduce the risk of getting
trapped at an inferior local maximum.

It does not guarantee a global optimum in
a general optimization problem.

## Implementation

This experiment demonstrates:

1. Simple Hill Climbing
2. Steepest-Ascent Hill Climbing
3. Stochastic Hill Climbing
4. Random-Restart Hill Climbing

Two objective functions are provided:

### Function 1: Single Maximum

    f(x) = -x^2 + 10x + 25

This function has one global maximum.

### Function 2: Multiple Peaks

    f(x) = max(
        20 - (x + 4)^2,
        30 - (x - 5)^2
    )

This function demonstrates how Hill Climbing
can terminate at an inferior local maximum.

The local peak at x = -4 has value 20.

The global peak at x = 5 has value 30.

## Algorithm

1. Start.
2. Define the objective function.
3. Define the search boundaries.
4. Select an initial state.
5. Evaluate the current objective value.
6. Generate valid neighboring states.
7. Evaluate the neighboring states.
8. Identify improving neighbors.
9. If no improving neighbor exists, terminate.
10. Otherwise, select an improving neighbor
    according to the chosen strategy.
11. Update the current state.
12. Repeat until no further improvement exists
    or the iteration limit is reached.
13. Display the final solution.
14. Stop.

## Pseudocode

    HILL_CLIMBING(Objective, InitialState):

        Current = InitialState

        repeat:

            Neighbors = GenerateNeighbors(Current)

            BestNeighbor = BestImprovingNeighbor

            if no improving neighbor exists:

                return Current

            Current = BestNeighbor

## Dry Run

Objective function:

    f(x) = -x^2 + 10x + 25

Initial state:

    x = 0

| Iteration | Current State | Objective Value |
|-----------|---------------|-----------------|
| 0 | 0 | 25 |
| 1 | 1 | 34 |
| 2 | 2 | 41 |
| 3 | 3 | 46 |
| 4 | 4 | 49 |
| 5 | 5 | 50 |

At x = 5:

    f(4) = 49
    f(5) = 50
    f(6) = 49

Neither neighbor provides an improvement.

The algorithm terminates.

## Final Solution

    Optimal State: 5
    Maximum Objective Value: 50
    Successful Moves: 5

## Local Maximum Problem

For the second objective function:

    f(x) = max(
        20 - (x + 4)^2,
        30 - (x - 5)^2
    )

Starting from x = -8:

    -8 -> -7 -> -6 -> -5 -> -4

The algorithm terminates at:

    x = -4
    f(x) = 20

However, the global maximum is:

    x = 5
    f(x) = 30

This demonstrates that Hill Climbing
does not always find the global optimum.

## Random-Restart Strategy

Random-Restart Hill Climbing performs multiple
independent searches from randomly selected
initial states.

The best final state among all runs is retained.

The random seed is fixed for reproducibility.

## Complexity Analysis

Let:

- I = Maximum number of iterations
- B = Number of neighboring states
- R = Number of random restarts

For steepest-ascent Hill Climbing:

    Time Complexity: O(I * B)

For Random-Restart Hill Climbing:

    Time Complexity: O(R * I * B)

These complexities assume constant-time
objective function evaluation.

For this one-dimensional experiment:

    B <= 2

Therefore, the core search takes O(I) time.

The core algorithm requires constant auxiliary
space when only the current state and best
neighbor are retained.

This implementation additionally stores the
search history for visualization.

    History Storage: O(I)

Random-restart history storage may require:

    O(R * I)

## Hill Climbing vs A* Search

| Feature | Hill Climbing | A* Search |
|---------|---------------|-----------|
| Search approach | Local search | State-space search |
| Evaluation | Objective value | g(n) + h(n) |
| Search frontier | Not maintained | Priority queue |
| Path cost | Not necessarily considered | Considered |
| Global optimality | Not guaranteed | Under appropriate conditions |
| Memory requirement | Usually low | Potentially high |
| Main purpose | Optimization | Goal-directed path search |

## Applications

- Job scheduling
- Resource allocation
- Feature selection
- Engineering optimization
- Robot configuration
- Timetable generation
- Network optimization
- Machine learning optimization
- Route improvement
- Constraint satisfaction

## Advantages

- Simple to understand and implement.
- Requires relatively little memory.
- Improves the objective value at each move.
- Useful for large optimization spaces.
- Can produce good solutions quickly.

## Limitations

- May become trapped at local maxima.
- May terminate on plateaus.
- Sensitive to the initial state.
- Does not guarantee a global optimum.
- Performance depends on neighborhood design.
- Random restarts introduce additional computation.

## Techniques to Overcome Limitations

- Random-Restart Hill Climbing
- Limited sideways moves
- Simulated Annealing
- Tabu Search
- Stochastic search
- Improved neighborhood design

## Generated Outputs

The program generates:

- Objective function visualization
- Search path visualization
- Convergence graph
- Algorithm comparison CSV
- Search history CSV

## Result

The Hill Climbing algorithm and its variants
are implemented using Python.

The single-maximum objective function has an
optimal solution of x = 5 with value 50.

The multiple-peak objective function demonstrates
the local maximum problem and the usefulness
of random restarts.

## References

1. Stuart Russell and Peter Norvig,
   Artificial Intelligence: A Modern Approach.

2. Python Documentation:
   https://docs.python.org/3/

3. Matplotlib Documentation:
   https://matplotlib.org/stable/

# Experiment 4: Hill Climbing Algorithm - Output

## Experimental Configuration

| Parameter | Value |
|-----------|-------|
| Lower bound | -10 |
| Upper bound | 20 |
| Step size | 1 |
| Maximum iterations | 100 |
| Random seed | 42 |
| Random-restart runs | 10 |

## Experiment A: Single Maximum

Objective function:

    f(x) = -x^2 + 10x + 25

Initial state:

    x = 0

## Search History

| Iteration | State | Objective Value |
|-----------|-------|-----------------|
| 0 | 0 | 25 |
| 1 | 1 | 34 |
| 2 | 2 | 41 |
| 3 | 3 | 46 |
| 4 | 4 | 49 |
| 5 | 5 | 50 |

## Final Result

    Final State: 5

    Maximum Objective Value: 50

    Successful Moves: 5

    Termination: No improving neighbor

## Mathematical Verification

    f'(x) = -2x + 10

    -2x + 10 = 0

    x = 5

    f''(x) = -2

    f(5) = 50

Therefore, x = 5 is the global maximum.

## Algorithm Comparison

| Algorithm | Final State | Value | Moves |
|-----------|-------------|-------|-------|
| Simple | 5 | 50 | 5 |
| Steepest-Ascent | 5 | 50 | 5 |
| Stochastic | 5 | 50 | 5 |

All three algorithms reach the same maximum
for this particular objective function
and initial state.

This does not imply that the algorithms
always produce identical results.

## Experiment B: Multiple Peaks

Objective function:

    f(x) = max(
        20 - (x + 4)^2,
        30 - (x - 5)^2
    )

Initial state:

    x = -8

## Search History

| Iteration | State | Objective Value |
|-----------|-------|-----------------|
| 0 | -8 | 4 |
| 1 | -7 | 11 |
| 2 | -6 | 16 |
| 3 | -5 | 19 |
| 4 | -4 | 20 |

## Final Result

    Final State: -4

    Final Objective Value: 20

    Successful Moves: 4

    Global Optimum Found: False

## Global Maximum Verification

    Global Maximum State: 5

    Global Maximum Value: 30

The algorithm terminates at an inferior
local maximum because no immediate neighbor
provides a higher objective value.

## Experiment C: Random-Restart Hill Climbing

Number of runs:

    10

Random seed:

    42

Expected best result:

    Best State: 5

    Best Objective Value: 30

    Global Optimum Found: True

The best result is selected from multiple
independent Hill Climbing runs.

Individual restart statistics should be
recorded after program execution.

## Generated Output Files

    outputs/
    ├── single_peak_search.png
    ├── convergence_comparison.png
    ├── local_maximum_problem.png
    ├── random_restart_best_path.png
    ├── random_restart_comparison.png
    ├── algorithm_comparison.csv
    └── search_history.csv

## Output Visualizations

### Single Peak Search

![Single Peak](outputs/single_peak_search.png)

### Convergence Comparison

![Convergence](outputs/convergence_comparison.png)

### Local Maximum Problem

![Local Maximum](outputs/local_maximum_problem.png)

### Random-Restart Best Path

![Best Path](outputs/random_restart_best_path.png)

### Random-Restart Comparison

![Random Restart](outputs/random_restart_comparison.png)

These images become available after executing
the program and uploading the generated files.

## Test Case 1: Initial State Zero

Function:

    single_peak

Input:

    Initial State: 0

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 5

## Test Case 2: Starting Left of Maximum

Input:

    Initial State: -5

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 10

## Test Case 3: Starting Right of Maximum

Input:

    Initial State: 10

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 5

## Test Case 4: Starting at Maximum

Input:

    Initial State: 5

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 0

## Test Case 5: Lower Boundary

Input:

    Initial State: -10

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 15

## Test Case 6: Upper Boundary

Input:

    Initial State: 20

Expected Output:

    Final State: 5
    Final Value: 50
    Successful Moves: 15

## Test Case 7: Local Maximum

Function:

    multiple_peaks

Input:

    Initial State: -8

Expected Output:

    Final State: -4
    Final Value: 20

## Test Case 8: Global Maximum Basin

Function:

    multiple_peaks

Input:

    Initial State: 8

Expected Output:

    Final State: 5
    Final Value: 30

## Test Case 9: Invalid Initial State

Input:

    Initial State: 25

Expected Output:

    ValueError:
    Initial state is outside the search domain.

## Test Case 10: Iteration Limit

Function:

    single_peak

Input:

    Initial State: 0
    Maximum Iterations: 2

Expected Output:

    Final State: 2
    Final Value: 41
    Successful Moves: 2
    Termination: Iteration limit reached

## Test Case 11: Plateau

Objective function:

    f(x) = 10

Input:

    Initial State: 0

Expected Output:

    Final State: 0
    Final Value: 10
    Successful Moves: 0

The strict-improvement algorithm does not
perform sideways moves.

## Test Case 12: Invalid Strategy

Input:

    Strategy: unknown

Expected Output:

    ValueError:
    Invalid Hill Climbing strategy.

## Complexity Analysis

| Algorithm | Core Time Complexity |
|-----------|----------------------|
| Simple Hill Climbing | O(I * B) |
| Steepest-Ascent | O(I * B) |
| Stochastic | O(I * B) |
| Random-Restart | O(R * I * B) |

Where:

- I = Iteration limit
- B = Number of neighbors
- R = Number of independent runs

These bounds assume constant-time objective
function evaluation.

Search histories require additional memory.

## Observations

1. Hill Climbing improves the current objective
   value at every successful move.

2. The algorithm does not require a complete
   search tree.

3. The initial state can affect the final result.

4. Hill Climbing can terminate at local maxima.

5. Strict improvement prevents sideways moves.

6. Random restarts can improve solution quality.

7. Random restarts do not guarantee global
   optimality for arbitrary problems.

8. Exhaustive search provides a reference result
   for the small integer domain in this experiment.

## Result

Hill Climbing and its variants are implemented
using Python.

The single-peak objective function reaches
a maximum value of 50 at x = 5.

The multiple-peak experiment demonstrates
the local maximum problem.

Random-Restart Hill Climbing demonstrates
an approach to improving the final solution.

## Verification Status

The deterministic sample results are derived
mathematically.

Actual Python execution, generated images,
CSV files and restart statistics should be
verified before submission.

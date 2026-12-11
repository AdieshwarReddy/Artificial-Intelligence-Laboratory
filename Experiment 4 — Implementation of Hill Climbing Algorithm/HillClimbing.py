"""
Experiment 4: Hill Climbing Algorithm

Implements:
1. Simple Hill Climbing
2. Steepest-Ascent Hill Climbing
3. Stochastic Hill Climbing
4. Random-Restart Hill Climbing
"""

import csv
import random

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


# Configuration

SEED = 42

LOWER_BOUND = -10

UPPER_BOUND = 20

MAX_ITERATIONS = 100

NUMBER_OF_RESTARTS = 10

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Objective function 1:
# Single global maximum

def single_peak(x):

    return -(x ** 2) + 10 * x + 25


# Objective function 2:
# Multiple local maxima

def multiple_peaks(x):

    first_peak = 20 - (x + 4) ** 2

    second_peak = 30 - (x - 5) ** 2

    return max(first_peak, second_peak)


# Generate valid neighboring states

def get_neighbors(
    current,
    lower_bound,
    upper_bound
):

    candidates = [
        current - 1,
        current + 1
    ]

    return [

        candidate

        for candidate in candidates

        if lower_bound <= candidate <= upper_bound

    ]


# General Hill Climbing implementation

def hill_climbing(
    objective,
    initial_state,
    strategy="steepest",
    lower_bound=LOWER_BOUND,
    upper_bound=UPPER_BOUND,
    max_iterations=MAX_ITERATIONS,
    rng=None
):

    valid_strategies = {
        "simple",
        "steepest",
        "stochastic"
    }

    if strategy not in valid_strategies:

        raise ValueError(
            "Invalid Hill Climbing strategy."
        )

    if lower_bound > upper_bound:

        raise ValueError(
            "Invalid search boundaries."
        )

    if not lower_bound <= initial_state <= upper_bound:

        raise ValueError(
            "Initial state is outside the search domain."
        )

    if max_iterations < 0:

        raise ValueError(
            "Iteration limit cannot be negative."
        )

    if rng is None:

        rng = random.Random(SEED)

    current = initial_state

    current_value = objective(current)

    history = [
        (current, current_value)
    ]

    evaluations = 1

    termination_reason = "Iteration limit reached"

    for _ in range(max_iterations):

        neighbors = get_neighbors(
            current,
            lower_bound,
            upper_bound
        )

        improving_neighbors = []

        # Evaluate neighboring states

        for neighbor in neighbors:

            neighbor_value = objective(neighbor)

            evaluations += 1

            if neighbor_value > current_value:

                improving_neighbors.append(
                    (neighbor, neighbor_value)
                )

                # Simple Hill Climbing selects
                # the first improving neighbor.

                if strategy == "simple":

                    break

        # Stop when no improvement exists

        if not improving_neighbors:

            termination_reason = (
                "No improving neighbor"
            )

            break

        # Select next state

        if strategy == "simple":

            next_state, next_value = (
                improving_neighbors[0]
            )

        elif strategy == "steepest":

            next_state, next_value = max(

                improving_neighbors,

                key=lambda item: item[1]

            )

        else:

            next_state, next_value = rng.choice(
                improving_neighbors
            )

        # Move to improved state

        current = next_state

        current_value = next_value

        history.append(
            (current, current_value)
        )

    return {

        "strategy": strategy,

        "initial_state": initial_state,

        "best_state": current,

        "best_value": current_value,

        "iterations": len(history) - 1,

        "evaluations": evaluations,

        "termination_reason": termination_reason,

        "history": history

    }


# Random-Restart Hill Climbing

def random_restart_hill_climbing(
    objective,
    restarts=NUMBER_OF_RESTARTS,
    lower_bound=LOWER_BOUND,
    upper_bound=UPPER_BOUND,
    seed=SEED
):

    if restarts <= 0:

        raise ValueError(
            "Number of restarts must be positive."
        )

    if lower_bound > upper_bound:

        raise ValueError(
            "Invalid search boundaries."
        )

    rng = random.Random(seed)

    all_results = []

    best_result = None

    for run in range(1, restarts + 1):

        initial_state = rng.randint(
            lower_bound,
            upper_bound
        )

        result = hill_climbing(

            objective,

            initial_state,

            strategy="steepest",

            lower_bound=lower_bound,

            upper_bound=upper_bound

        )

        result["run"] = run

        all_results.append(result)

        if (

            best_result is None

            or result["best_value"]
            > best_result["best_value"]

        ):

            best_result = result

    summary = best_result.copy()

    summary["strategy"] = "random_restart"

    summary["restarts"] = restarts

    summary["all_results"] = all_results

    summary["total_iterations"] = sum(

        result["iterations"]

        for result in all_results

    )

    summary["total_evaluations"] = sum(

        result["evaluations"]

        for result in all_results

    )

    return summary


# Exhaustive search for verification
# Only suitable for this small integer domain.

def exhaustive_search(
    objective,
    lower_bound=LOWER_BOUND,
    upper_bound=UPPER_BOUND
):

    states = range(
        lower_bound,
        upper_bound + 1
    )

    best_state = max(
        states,
        key=objective
    )

    return best_state, objective(best_state)


# Display individual search results

def display_result(result):

    print("\n" + "=" * 55)

    print(
        result["strategy"].replace(
            "_", " "
        ).upper()
    )

    print("=" * 55)

    print(
        "Initial State:",
        result["initial_state"]
    )

    print("\nSearch History")

    print("-" * 40)

    print(
        f"{'Iteration':<12}"
        f"{'State':<12}"
        f"{'Value':<12}"
    )

    for iteration, (state, value) in enumerate(
        result["history"]
    ):

        print(
            f"{iteration:<12}"
            f"{state:<12}"
            f"{value:<12}"
        )

    print("\nFinal State:", result["best_state"])

    print(
        "Final Objective Value:",
        result["best_value"]
    )

    print(
        "Successful Moves:",
        result["iterations"]
    )

    print(
        "Objective Evaluations:",
        result["evaluations"]
    )

    print(
        "Termination:",
        result["termination_reason"]
    )

    if result["strategy"] == "random_restart":

        print(
            "Number of Runs:",
            result["restarts"]
        )

        print(
            "Total Successful Moves:",
            result["total_iterations"]
        )

        print(
            "Total Objective Evaluations:",
            result["total_evaluations"]
        )


# Display random-restart results

def display_restart_results(result):

    print("\nRandom-Restart Run Summary")

    print("-" * 55)

    print(
        f"{'Run':<8}"
        f"{'Start':<10}"
        f"{'End':<10}"
        f"{'Value':<10}"
        f"{'Moves':<10}"
    )

    for run in result["all_results"]:

        print(

            f"{run['run']:<8}"

            f"{run['initial_state']:<10}"

            f"{run['best_state']:<10}"

            f"{run['best_value']:<10}"

            f"{run['iterations']:<10}"

        )


# Save objective and search-path plot

def plot_search_path(
    objective,
    result,
    filename,
    title
):

    x_values = [

        LOWER_BOUND + i * 0.05

        for i in range(
            (UPPER_BOUND - LOWER_BOUND) * 20 + 1
        )

    ]

    y_values = [
        objective(x)
        for x in x_values
    ]

    history_x = [
        state
        for state, _ in result["history"]
    ]

    history_y = [
        value
        for _, value in result["history"]
    ]

    global_x, global_y = exhaustive_search(
        objective
    )

    plt.figure(figsize=(10, 6))

    plt.plot(
        x_values,
        y_values,
        label="Objective Function"
    )

    plt.plot(

        history_x,

        history_y,

        marker="o",

        linestyle="--",

        label="Hill Climbing Path"

    )

    plt.scatter(

        [history_x[0]],

        [history_y[0]],

        s=100,

        label="Initial State",

        zorder=5

    )

    plt.scatter(

        [result["best_state"]],

        [result["best_value"]],

        s=130,

        marker="X",

        label="Final State",

        zorder=6

    )

    plt.scatter(

        [global_x],

        [global_y],

        s=160,

        marker="*",

        label="Global Maximum",

        zorder=7

    )

    plt.xlabel("State (x)")

    plt.ylabel("Objective Value")

    plt.title(title)

    plt.grid(alpha=0.3)

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=200
    )

    plt.close()


# Plot convergence history

def plot_convergence(results):

    plt.figure(figsize=(10, 6))

    for result in results:

        values = [

            value

            for _, value in result["history"]

        ]

        plt.plot(

            range(len(values)),

            values,

            marker="o",

            label=result["strategy"]

        )

    plt.xlabel("Successful Moves")

    plt.ylabel("Objective Value")

    plt.title(
        "Hill Climbing Convergence Comparison"
    )

    plt.legend()

    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(

        OUTPUT_DIR / "convergence_comparison.png",

        dpi=200

    )

    plt.close()


# Plot random-restart results

def plot_restart_comparison(result):

    runs = [

        item["run"]

        for item in result["all_results"]

    ]

    values = [

        item["best_value"]

        for item in result["all_results"]

    ]

    plt.figure(figsize=(10, 6))

    plt.bar(
        runs,
        values
    )

    plt.axhline(

        y=result["best_value"],

        linestyle="--",

        label="Best Result Found"

    )

    plt.xlabel("Run Number")

    plt.ylabel("Final Objective Value")

    plt.title(
        "Random-Restart Hill Climbing"
    )

    plt.xticks(runs)

    plt.legend()

    plt.tight_layout()

    plt.savefig(

        OUTPUT_DIR / "random_restart_comparison.png",

        dpi=200

    )

    plt.close()


# Save algorithm comparison

def save_comparison(records):

    fields = [

        "problem",

        "strategy",

        "initial_state",

        "best_state",

        "best_value",

        "iterations",

        "evaluations",

        "total_iterations",

        "total_evaluations",

        "termination_reason"

    ]

    with open(

        OUTPUT_DIR / "algorithm_comparison.csv",

        "w",

        newline="",

        encoding="utf-8"

    ) as file:

        writer = csv.DictWriter(

            file,

            fieldnames=fields,

            extrasaction="ignore"

        )

        writer.writeheader()

        for problem, result in records:

            row = result.copy()

            row["problem"] = problem

            row.setdefault(
                "total_iterations",
                result["iterations"]
            )

            row.setdefault(
                "total_evaluations",
                result["evaluations"]
            )

            writer.writerow(row)


# Save search history

def save_history(records):

    with open(

        OUTPUT_DIR / "search_history.csv",

        "w",

        newline="",

        encoding="utf-8"

    ) as file:

        writer = csv.writer(file)

        writer.writerow([

            "Problem",

            "Strategy",

            "Run",

            "Iteration",

            "State",

            "Objective_Value"

        ])

        for problem, result in records:

            runs = result.get(
                "all_results",
                [result]
            )

            for run in runs:

                for iteration, (state, value) in enumerate(
                    run["history"]
                ):

                    writer.writerow([

                        problem,

                        result["strategy"],

                        run.get("run", 1),

                        iteration,

                        state,

                        value

                    ])


# Main experiment

def main():

    print("=" * 60)

    print("HILL CLIMBING OPTIMIZATION ALGORITHM")

    print("=" * 60)

    print(
        "Search Domain:",
        LOWER_BOUND,
        "to",
        UPPER_BOUND
    )

    records = []

    # Experiment A:
    # Single-maximum objective function

    print("\nEXPERIMENT A: SINGLE MAXIMUM")

    print("f(x) = -x^2 + 10x + 25")

    initial_state = 0

    single_results = []

    for strategy in [

        "simple",

        "steepest",

        "stochastic"

    ]:

        result = hill_climbing(

            single_peak,

            initial_state,

            strategy=strategy,

            rng=random.Random(SEED)

        )

        single_results.append(result)

        records.append(
            ("single_peak", result)
        )

        display_result(result)

    global_state, global_value = exhaustive_search(
        single_peak
    )

    print("\nExhaustive Verification")

    print("Global Maximum State:", global_state)

    print("Global Maximum Value:", global_value)

    plot_search_path(

        single_peak,

        single_results[1],

        "single_peak_search.png",

        "Hill Climbing: Single Maximum"

    )

    plot_convergence(single_results)

    # Experiment B:
    # Local maximum problem

    print("\nEXPERIMENT B: MULTIPLE PEAKS")

    local_result = hill_climbing(

        multiple_peaks,

        initial_state=-8,

        strategy="steepest"

    )

    records.append(
        ("multiple_peaks", local_result)
    )

    display_result(local_result)

    global_state, global_value = exhaustive_search(
        multiple_peaks
    )

    print("\nGlobal Maximum State:", global_state)

    print("Global Maximum Value:", global_value)

    print(

        "Global Optimum Found:",

        local_result["best_value"] == global_value

    )

    plot_search_path(

        multiple_peaks,

        local_result,

        "local_maximum_problem.png",

        "Hill Climbing: Local Maximum Problem"

    )

    # Experiment C:
    # Random-Restart Hill Climbing

    print("\nEXPERIMENT C: RANDOM RESTART")

    restart_result = random_restart_hill_climbing(

        multiple_peaks,

        restarts=NUMBER_OF_RESTARTS,

        seed=SEED

    )

    records.append(
        ("multiple_peaks", restart_result)
    )

    display_restart_results(restart_result)

    display_result(restart_result)

    print(

        "Global Optimum Found:",

        restart_result["best_value"] == global_value

    )

    plot_search_path(

        multiple_peaks,

        restart_result,

        "random_restart_best_path.png",

        "Random-Restart Hill Climbing: Best Path"

    )

    plot_restart_comparison(restart_result)

    # Save experimental results

    save_comparison(records)

    save_history(records)

    print("\n" + "=" * 60)

    print("EXPERIMENT SUMMARY")

    print("=" * 60)

    print(

        "Single Peak Maximum:",

        single_results[1]["best_value"]

    )

    print(

        "Local Maximum:",

        local_result["best_value"]

    )

    print(

        "Random-Restart Best Value:",

        restart_result["best_value"]

    )

    print(

        "\nOutput files saved in:",

        OUTPUT_DIR

    )


if __name__ == "__main__":

    main()

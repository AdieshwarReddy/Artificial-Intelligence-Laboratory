"""
Experiment 6: N-Queens Problem Using Backtracking

Features:
- All valid solution enumeration
- Efficient conflict checking using sets
- Solution verification
- Chessboard visualization
- Search statistics
- CSV output
"""

import csv
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"

KNOWN_COUNTS = {
    1: 1,
    2: 0,
    3: 0,
    4: 2,
    5: 10,
    6: 4,
    7: 40,
    8: 92,
    9: 352,
    10: 724,
    11: 2680,
    12: 14200
}


# Solve N-Queens using backtracking

def solve_n_queens(n):

    if not isinstance(n, int) or not 1 <= n <= 12:
        raise ValueError("N must be between 1 and 12.")

    solutions = []
    positions = [-1] * n

    occupied_columns = set()
    main_diagonals = set()
    anti_diagonals = set()

    statistics = {
        "recursive_calls": 0,
        "positions_checked": 0,
        "conflicts_rejected": 0,
        "queens_placed": 0,
        "queens_removed": 0
    }

    def backtrack(row):

        statistics["recursive_calls"] += 1

        # All queens have been placed

        if row == n:
            solutions.append(positions.copy())
            return

        for column in range(n):

            statistics["positions_checked"] += 1

            main_diagonal = row - column
            anti_diagonal = row + column

            # Reject conflicting positions

            if (
                column in occupied_columns
                or main_diagonal in main_diagonals
                or anti_diagonal in anti_diagonals
            ):
                statistics["conflicts_rejected"] += 1
                continue

            # Place queen

            positions[row] = column

            occupied_columns.add(column)
            main_diagonals.add(main_diagonal)
            anti_diagonals.add(anti_diagonal)

            statistics["queens_placed"] += 1

            # Explore the next row

            backtrack(row + 1)

            # Undo the current placement

            positions[row] = -1

            occupied_columns.remove(column)
            main_diagonals.remove(main_diagonal)
            anti_diagonals.remove(anti_diagonal)

            statistics["queens_removed"] += 1

    start_time = time.perf_counter()

    backtrack(0)

    elapsed_time = time.perf_counter() - start_time

    return {
        "n": n,
        "solutions": solutions,
        "solution_count": len(solutions),
        "statistics": statistics,
        "execution_time": elapsed_time
    }


# Verify a solution independently

def verify_solution(solution):

    n = len(solution)

    if n == 0:
        return False

    if any(
        not isinstance(column, int)
        or not 0 <= column < n
        for column in solution
    ):
        return False

    for i in range(n):

        for j in range(i + 1, n):

            # Column conflict

            if solution[i] == solution[j]:
                return False

            # Diagonal conflict

            if abs(solution[i] - solution[j]) == abs(i - j):
                return False

    return True


# Convert solution into a chessboard

def create_board(solution):

    n = len(solution)

    board = []

    for row in range(n):

        cells = ["."] * n
        cells[solution[row]] = "Q"

        board.append(cells)

    return board


# Display chessboard

def display_board(solution):

    board = create_board(solution)

    for row in board:
        print(" ".join(row))


# Display solution coordinates

def display_coordinates(solution):

    for row, column in enumerate(solution):

        print(
            f"Queen {row + 1}: "
            f"Row {row + 1}, "
            f"Column {column + 1}"
        )


# Generate chessboard visualization

def visualize_solution(solution, filename):

    n = len(solution)

    figure, ax = plt.subplots(figsize=(8, 8))

    for row in range(n):

        for column in range(n):

            color = (
                "#F0D9B5"
                if (row + column) % 2 == 0
                else "#B58863"
            )

            square = Rectangle(
                (column, n - row - 1),
                1,
                1,
                facecolor=color,
                edgecolor="black",
                linewidth=0.5
            )

            ax.add_patch(square)

    for row, column in enumerate(solution):

        ax.text(
            column + 0.5,
            n - row - 0.5,
            "Q",
            fontsize=max(12, 120 // n),
            fontweight="bold",
            color="#17212B",
            ha="center",
            va="center"
        )

    ax.set_xlim(0, n)
    ax.set_ylim(0, n)
    ax.set_aspect("equal")

    ax.set_xticks([
        i + 0.5 for i in range(n)
    ])

    ax.set_xticklabels([
        str(i + 1) for i in range(n)
    ])

    ax.set_yticks([
        i + 0.5 for i in range(n)
    ])

    ax.set_yticklabels([
        str(n - i) for i in range(n)
    ])

    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

    ax.set_title(
        f"{n}-Queens Problem: Valid Solution"
    )

    ax.tick_params(length=0)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(figure)


# Save all solutions to CSV

def save_solutions(result):

    n = result["n"]

    with open(
        OUTPUT_DIR / "solutions.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Solution_Number"]
            + [f"Row_{i + 1}" for i in range(n)]
            + ["Valid"]
        )

        for index, solution in enumerate(
            result["solutions"],
            start=1
        ):

            writer.writerow(
                [index]
                + [column + 1 for column in solution]
                + [verify_solution(solution)]
            )


# Save search statistics

def save_statistics(result):

    with open(
        OUTPUT_DIR / "search_statistics.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])

        writer.writerow(["N", result["n"]])

        writer.writerow([
            "Total_Solutions",
            result["solution_count"]
        ])

        writer.writerow([
            "Execution_Time_Seconds",
            result["execution_time"]
        ])

        for key, value in result["statistics"].items():
            writer.writerow([key, value])

        writer.writerow([
            "Known_Solution_Count",
            KNOWN_COUNTS[result["n"]]
        ])

        writer.writerow([
            "Count_Verified",
            result["solution_count"]
            == KNOWN_COUNTS[result["n"]]
        ])


# Display experiment results

def display_results(result):

    n = result["n"]
    solutions = result["solutions"]

    print("\n" + "=" * 50)
    print(f"{n}-QUEENS PROBLEM RESULTS")
    print("=" * 50)

    print("Chessboard Size:", f"{n} x {n}")
    print("Number of Queens:", n)
    print("Total Solutions:", len(solutions))

    if not solutions:

        print("\nNo valid solution exists.")

    else:

        # Limit terminal output for large solution sets

        display_limit = min(5, len(solutions))

        for index, solution in enumerate(
            solutions[:display_limit],
            start=1
        ):

            print(f"\nSolution {index}")
            print("-" * 30)

            display_board(solution)

            print("\nColumn Representation:", solution)

            print(
                "Valid Solution:",
                verify_solution(solution)
            )

        if len(solutions) > display_limit:

            print(
                f"\nShowing {display_limit} of "
                f"{len(solutions)} solutions."
            )

            print(
                "All solutions are available "
                "in solutions.csv."
            )

        print("\nFirst Solution Coordinates")
        print("-" * 30)

        display_coordinates(solutions[0])

    print("\nSearch Statistics")
    print("-" * 30)

    for key, value in result["statistics"].items():

        print(
            f"{key.replace('_', ' ').title()}: "
            f"{value}"
        )

    print(
        "Execution Time:",
        f"{result['execution_time']:.6f} seconds"
    )

    print("\nVerification")
    print("-" * 30)

    print(
        "All Recorded Solutions Valid:",
        all(verify_solution(s) for s in solutions)
    )

    print(
        "Known Solution Count:",
        KNOWN_COUNTS[n]
    )

    print(
        "Solution Count Verified:",
        len(solutions) == KNOWN_COUNTS[n]
    )


# Execute experiment and save results

def execute_experiment(n):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    result = solve_n_queens(n)

    display_results(result)

    save_solutions(result)
    save_statistics(result)

    image_path = OUTPUT_DIR / "first_solution.png"

    if result["solutions"]:

        visualize_solution(
            result["solutions"][0],
            "first_solution.png"
        )

    elif image_path.exists():

        # Remove an old visualization when
        # the current problem has no solution.

        image_path.unlink()

    print("\nOutput files saved in:", OUTPUT_DIR)


# Compare known solution counts

def compare_solution_counts():

    print("\nN-Queens Solution Count Verification")
    print("-" * 55)

    print(
        f"{'N':<8}"
        f"{'Computed':<14}"
        f"{'Expected':<14}"
        f"{'Verified':<12}"
    )

    for n in range(1, 9):

        result = solve_n_queens(n)

        actual = result["solution_count"]
        expected = KNOWN_COUNTS[n]

        print(
            f"{n:<8}"
            f"{actual:<14}"
            f"{expected:<14}"
            f"{str(actual == expected):<12}"
        )


# Read valid chessboard size

def read_board_size():

    while True:

        try:

            n = int(input("Enter number of queens (1-12): "))

            if 1 <= n <= 12:
                return n

            print("Enter a number between 1 and 12.")

        except ValueError:

            print("Enter a valid integer.")


# Main program

def main():

    while True:

        print("\n" + "=" * 50)
        print("N-QUEENS USING BACKTRACKING")
        print("=" * 50)

        print("1. Solve 4-Queens Problem")
        print("2. Solve 8-Queens Problem")
        print("3. Enter Custom Board Size")
        print("4. Compare Solution Counts (N = 1 to 8)")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            execute_experiment(4)

        elif choice == "2":

            execute_experiment(8)

        elif choice == "3":

            execute_experiment(read_board_size())

        elif choice == "4":

            compare_solution_counts()

        elif choice == "5":

            print("Program terminated.")
            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

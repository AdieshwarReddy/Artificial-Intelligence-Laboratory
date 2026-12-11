"""
Experiment 3: A* Algorithm for
Travelling Salesman Problem.

Uses an admissible MST-based heuristic
to find a minimum-cost tour.
"""

import heapq
import math

from functools import lru_cache
from itertools import count


# Validate the distance matrix

def validate_matrix(matrix):

    n = len(matrix)

    if n < 2:
        raise ValueError(
            "At least two cities are required."
        )

    if any(len(row) != n for row in matrix):
        raise ValueError(
            "Distance matrix must be square."
        )

    for i in range(n):

        for j in range(n):

            value = matrix[i][j]

            if not math.isfinite(value) or value < 0:
                raise ValueError(
                    "Distances must be finite "
                    "and non-negative."
                )

            if i == j and value != 0:
                raise ValueError(
                    "Diagonal values must be zero."
                )

            if value != matrix[j][i]:
                raise ValueError(
                    "Distance matrix must be symmetric."
                )


# A* Travelling Salesman Problem

def a_star_tsp(matrix, start=0):

    validate_matrix(matrix)

    n = len(matrix)

    if not 0 <= start < n:
        raise ValueError("Invalid starting city.")

    all_visited = (1 << n) - 1

    initial_mask = 1 << start

    # Calculate MST cost using Prim's algorithm.
    # Cache results for repeated subsets.

    @lru_cache(maxsize=None)
    def mst_cost(mask):

        vertices = [

            i for i in range(n)

            if mask & (1 << i)

        ]

        if len(vertices) <= 1:
            return 0

        first = vertices[0]

        remaining = set(vertices[1:])

        minimum_edges = {

            v: matrix[first][v]

            for v in remaining

        }

        total_cost = 0

        while remaining:

            vertex = min(

                remaining,

                key=lambda v: minimum_edges[v]

            )

            total_cost += minimum_edges[vertex]

            remaining.remove(vertex)

            for neighbor in remaining:

                minimum_edges[neighbor] = min(

                    minimum_edges[neighbor],

                    matrix[vertex][neighbor]

                )

        return total_cost


    # MST-based heuristic

    def heuristic(current, visited_mask):

        unvisited_mask = (
            all_visited ^ visited_mask
        )

        if unvisited_mask == 0:

            return matrix[current][start]

        unvisited = [

            i for i in range(n)

            if unvisited_mask & (1 << i)

        ]

        entry_cost = min(

            matrix[current][city]

            for city in unvisited

        )

        return_cost = min(

            matrix[city][start]

            for city in unvisited

        )

        return (

            mst_cost(unvisited_mask)

            + entry_cost

            + return_cost

        )


    # Priority queue

    priority_queue = []

    sequence = count()

    initial_h = heuristic(
        start,
        initial_mask
    )

    # Queue entry:
    # (f, g, sequence, current, mask, path)

    heapq.heappush(

        priority_queue,

        (

            initial_h,

            0,

            next(sequence),

            start,

            initial_mask,

            (start,)

        )

    )

    # Best known cost for each state

    best_cost = {

        (start, initial_mask): 0

    }

    expanded_states = 0

    generated_states = 1

    print(
        "\nInitial Heuristic Value:",
        initial_h
    )

    while priority_queue:

        (

            f_value,

            g_value,

            _,

            current,

            visited_mask,

            path

        ) = heapq.heappop(priority_queue)

        state = (current, visited_mask)

        # Ignore outdated queue entries

        if g_value > best_cost.get(
            state,
            math.inf
        ):

            continue

        expanded_states += 1

        # Goal: all cities visited and
        # returned to the starting city

        if (
            visited_mask == all_visited
            and current == start
        ):

            return {

                "path": list(path),

                "cost": g_value,

                "expanded_states": expanded_states,

                "generated_states": generated_states,

                "initial_heuristic": initial_h

            }

        # All cities visited:
        # generate return transition

        if visited_mask == all_visited:

            candidates = [start]

        else:

            candidates = [

                city for city in range(n)

                if not visited_mask & (1 << city)

            ]

        # Generate successor states

        for next_city in candidates:

            new_mask = (

                visited_mask | (1 << next_city)

            )

            new_g = (

                g_value + matrix[current][next_city]

            )

            new_state = (next_city, new_mask)

            # Retain only improved costs

            if new_g >= best_cost.get(
                new_state,
                math.inf
            ):

                continue

            best_cost[new_state] = new_g

            new_h = heuristic(
                next_city,
                new_mask
            )

            new_f = new_g + new_h

            new_path = path + (next_city,)

            heapq.heappush(

                priority_queue,

                (

                    new_f,

                    new_g,

                    next(sequence),

                    next_city,

                    new_mask,

                    new_path

                )

            )

            generated_states += 1

    return None


# Example distance matrix

def create_example():

    cities = ["A", "B", "C", "D"]

    matrix = [

        [0, 10, 15, 20],

        [10, 0, 35, 25],

        [15, 35, 0, 30],

        [20, 25, 30, 0]

    ]

    return cities, matrix


# Read integer within a range

def read_integer(prompt, minimum, maximum):

    while True:

        try:

            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value

            print(
                f"Enter a value between "
                f"{minimum} and {maximum}."
            )

        except ValueError:

            print("Enter a valid integer.")


# Create custom symmetric graph

def create_custom_graph():

    n = read_integer(

        "Enter number of cities (2-12): ",

        2,

        12

    )

    cities = [

        chr(ord("A") + i)

        for i in range(n)

    ]

    matrix = [

        [0] * n

        for _ in range(n)

    ]

    print("\nEnter travelling distances.")

    for i in range(n):

        for j in range(i + 1, n):

            while True:

                try:

                    distance = int(

                        input(

                            f"Distance from "
                            f"{cities[i]} to "
                            f"{cities[j]}: "

                        )

                    )

                    if distance < 0:

                        print(
                            "Distance cannot be negative."
                        )

                        continue

                    matrix[i][j] = distance

                    matrix[j][i] = distance

                    break

                except ValueError:

                    print("Enter a valid integer.")

    return cities, matrix


# Display distance matrix

def display_matrix(cities, matrix):

    print("\nDistance Matrix")

    print("-" * 50)

    print(
        f"{'City':>8}",
        end=""
    )

    for city in cities:

        print(
            f"{city:>8}",
            end=""
        )

    print()

    for i, row in enumerate(matrix):

        print(
            f"{cities[i]:>8}",
            end=""
        )

        for distance in row:

            print(
                f"{distance:>8}",
                end=""
            )

        print()


# Display final results

def display_results(cities, matrix, result):

    if result is None:

        print("No valid tour found.")

        return

    path = result["path"]

    named_path = [

        cities[city]

        for city in path

    ]

    print("\n" + "=" * 50)

    print("A* TSP FINAL RESULTS")

    print("=" * 50)

    print(

        "Optimal Tour:",

        " -> ".join(named_path)

    )

    print(
        "Minimum Travelling Cost:",
        result["cost"]
    )

    print("\nIndividual Travelling Costs")

    print("-" * 40)

    for i in range(len(path) - 1):

        source = path[i]

        destination = path[i + 1]

        print(

            f"{cities[source]} -> "

            f"{cities[destination]} = "

            f"{matrix[source][destination]}"

        )

    print("\nSearch Statistics")

    print("-" * 40)

    print(

        "Initial Heuristic:",

        result["initial_heuristic"]

    )

    print(

        "Expanded States:",

        result["expanded_states"]

    )

    print(

        "Generated States:",

        result["generated_states"]

    )

    # Verify the tour structure and cost

    valid_tour = (

        len(path) == len(cities) + 1

        and path[0] == path[-1]

        and set(path[:-1]) == set(range(len(cities)))

    )

    calculated_cost = sum(

        matrix[path[i]][path[i + 1]]

        for i in range(len(path) - 1)

    )

    print("\nVerification")

    print("-" * 40)

    print("Valid Tour:", valid_tour)

    print(

        "Cost Verified:",

        calculated_cost == result["cost"]

    )


# Execute experiment

def execute_tsp(cities, matrix):

    display_matrix(cities, matrix)

    print(
        "\nAvailable Cities:",
        ", ".join(cities)
    )

    start_city = input(

        "Enter starting city: "

    ).strip().upper()

    if start_city not in cities:

        print("Invalid starting city.")

        return

    start = cities.index(start_city)

    result = a_star_tsp(
        matrix,
        start
    )

    display_results(
        cities,
        matrix,
        result
    )


# Main program

def main():

    while True:

        print("\n" + "=" * 50)

        print("A* TRAVELLING SALESMAN PROBLEM")

        print("=" * 50)

        print("1. Use Example Distance Matrix")

        print("2. Create Custom Distance Matrix")

        print("3. Exit")

        choice = input(

            "\nEnter your choice: "

        ).strip()

        if choice == "1":

            cities, matrix = create_example()

            execute_tsp(cities, matrix)

        elif choice == "2":

            cities, matrix = create_custom_graph()

            execute_tsp(cities, matrix)

        elif choice == "3":

            print("Program terminated.")

            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":

    main()

"""
Experiment 5: Graph Coloring Using CSP

Implements:
1. Basic backtracking
2. Minimum Remaining Values
3. Degree heuristic
4. Least Constraining Value
5. Forward checking
6. Chromatic number calculation
7. Graph visualization
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import networkx as nx


OUTPUT_DIR = (
    Path(__file__).resolve().parent / "outputs"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


COLOR_NAMES = [
    "Red",
    "Green",
    "Blue",
    "Yellow",
    "Purple",
    "Orange",
    "Pink",
    "Cyan",
    "Brown",
    "Gray",
    "Magenta",
    "Olive"
]


# Create example graph

def create_example_graph():

    return {
        "A": ["B", "C"],
        "B": ["A", "C", "D"],
        "C": ["A", "B", "D", "E"],
        "D": ["B", "C", "E"],
        "E": ["C", "D"]
    }


# Validate undirected graph

def validate_graph(graph):

    if not graph:
        raise ValueError("Graph cannot be empty.")

    for vertex, neighbors in graph.items():

        if vertex in neighbors:
            raise ValueError(
                "Self-loops prevent proper coloring."
            )

        for neighbor in neighbors:

            if neighbor not in graph:
                raise ValueError("Unknown vertex.")

            if vertex not in graph[neighbor]:
                raise ValueError(
                    "Graph must be undirected."
                )


# Check whether a color is safe

def is_safe(graph, vertex, color, assignment):

    return all(
        assignment.get(neighbor) != color
        for neighbor in graph[vertex]
    )


# Determine currently legal colors

def legal_colors(graph, vertex, colors, assignment):

    return [
        color
        for color in colors
        if is_safe(
            graph,
            vertex,
            color,
            assignment
        )
    ]


# Select variable using MRV and degree heuristic

def select_variable(graph, colors, assignment):

    unassigned = [
        vertex
        for vertex in graph
        if vertex not in assignment
    ]

    def priority(vertex):

        remaining_values = len(
            legal_colors(
                graph,
                vertex,
                colors,
                assignment
            )
        )

        unassigned_degree = sum(
            neighbor not in assignment
            for neighbor in graph[vertex]
        )

        return (
            remaining_values,
            -unassigned_degree
        )

    return min(unassigned, key=priority)


# Least Constraining Value ordering

def order_colors(graph, vertex, colors, assignment):

    available = legal_colors(
        graph,
        vertex,
        colors,
        assignment
    )

    def eliminated_values(color):

        return sum(
            color in legal_colors(
                graph,
                neighbor,
                colors,
                assignment
            )
            for neighbor in graph[vertex]
            if neighbor not in assignment
        )

    return sorted(
        available,
        key=eliminated_values
    )


# Forward checking

def forward_check(graph, colors, assignment):

    for vertex in graph:

        if vertex not in assignment:

            remaining = legal_colors(
                graph,
                vertex,
                colors,
                assignment
            )

            if not remaining:
                return False

    return True


# General CSP graph coloring solver

def solve_graph_coloring(
    graph,
    number_of_colors,
    optimized=True
):

    validate_graph(graph)

    if number_of_colors <= 0:
        raise ValueError(
            "Number of colors must be positive."
        )

    colors = list(range(number_of_colors))

    assignment = {}

    statistics = {
        "recursive_calls": 0,
        "assignments_tried": 0,
        "backtracks": 0,
        "forward_prunes": 0
    }

    def backtrack():

        statistics["recursive_calls"] += 1

        # Goal condition

        if len(assignment) == len(graph):
            return assignment.copy()

        # Variable selection

        if optimized:

            vertex = select_variable(
                graph,
                colors,
                assignment
            )

            candidates = order_colors(
                graph,
                vertex,
                colors,
                assignment
            )

        else:

            vertex = next(
                v for v in graph
                if v not in assignment
            )

            candidates = legal_colors(
                graph,
                vertex,
                colors,
                assignment
            )

        # Try available colors

        for color in candidates:

            assignment[vertex] = color

            statistics["assignments_tried"] += 1

            if optimized and not forward_check(
                graph,
                colors,
                assignment
            ):

                statistics["forward_prunes"] += 1

            else:

                result = backtrack()

                if result is not None:
                    return result

            # Undo failed assignment

            del assignment[vertex]

            statistics["backtracks"] += 1

        return None

    solution = backtrack()

    return {
        "solution": solution,
        "statistics": statistics,
        "number_of_colors": number_of_colors,
        "method": (
            "Optimized CSP"
            if optimized
            else "Basic Backtracking"
        )
    }


# Verify complete color assignment

def verify_coloring(graph, assignment):

    if assignment is None:
        return False

    if set(assignment) != set(graph):
        return False

    for vertex, neighbors in graph.items():

        for neighbor in neighbors:

            if assignment[vertex] == assignment[neighbor]:
                return False

    return True


# Find the chromatic number

def find_chromatic_number(graph):

    validate_graph(graph)

    search_results = []

    for k in range(1, len(graph) + 1):

        result = solve_graph_coloring(
            graph,
            k,
            optimized=True
        )

        search_results.append(result)

        if result["solution"] is not None:

            return (
                k,
                result["solution"],
                search_results
            )

    return None, None, search_results


# Convert color index to a readable name

def get_color_name(index):

    if index < len(COLOR_NAMES):
        return COLOR_NAMES[index]

    return f"Color {index + 1}"


# Display graph

def display_graph(graph):

    print("\nGraph Adjacency List")
    print("-" * 40)

    for vertex, neighbors in graph.items():

        print(
            f"{vertex}: "
            f"{', '.join(neighbors) or 'None'}"
        )

    edge_count = sum(
        len(neighbors)
        for neighbors in graph.values()
    ) // 2

    print("\nNumber of Vertices:", len(graph))
    print("Number of Edges:", edge_count)


# Display solver results

def display_result(graph, result):

    print("\n" + "=" * 50)
    print(result["method"].upper())
    print("=" * 50)

    print(
        "Available Colors:",
        result["number_of_colors"]
    )

    solution = result["solution"]

    if solution is None:

        print(
            "No valid coloring exists "
            "with the available colors."
        )

    else:

        print("\nColor Assignment")
        print("-" * 30)

        for vertex in graph:

            print(
                f"{vertex}: "
                f"{get_color_name(solution[vertex])}"
            )

        print(
            "\nColors Used:",
            len(set(solution.values()))
        )

        print(
            "Valid Coloring:",
            verify_coloring(graph, solution)
        )

    print("\nSearch Statistics")
    print("-" * 30)

    for name, value in result["statistics"].items():

        print(
            f"{name.replace('_', ' ').title()}: "
            f"{value}"
        )


# Visualize graph coloring

def visualize_graph(graph, assignment):

    G = nx.Graph()

    G.add_nodes_from(graph)

    for vertex, neighbors in graph.items():

        for neighbor in neighbors:

            G.add_edge(vertex, neighbor)

    palette = [
        "#e74c3c",
        "#27ae60",
        "#3498db",
        "#f1c40f",
        "#9b59b6",
        "#e67e22",
        "#ff69b4",
        "#00bcd4",
        "#795548",
        "#9e9e9e",
        "#d81b60",
        "#808000"
    ]

    node_colors = [
        palette[assignment[vertex] % len(palette)]
        for vertex in G.nodes()
    ]

    positions = nx.spring_layout(
        G,
        seed=42
    )

    labels = {
        vertex: (
            f"{vertex}\n"
            f"{get_color_name(assignment[vertex])}"
        )
        for vertex in G.nodes()
    }

    plt.figure(figsize=(10, 7))

    nx.draw_networkx_edges(
        G,
        positions,
        width=2,
        alpha=0.7
    )

    nx.draw_networkx_nodes(
        G,
        positions,
        node_color=node_colors,
        node_size=2200,
        edgecolors="black"
    )

    nx.draw_networkx_labels(
        G,
        positions,
        labels=labels,
        font_size=9,
        font_weight="bold"
    )

    plt.title(
        "Graph Coloring Using CSP\n"
        f"Colors Used: {len(set(assignment.values()))}"
    )

    plt.axis("off")
    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / "colored_graph.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()


# Save algorithm comparison

def save_comparison(results):

    with open(
        OUTPUT_DIR / "algorithm_comparison.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Method",
            "Available_Colors",
            "Solution_Found",
            "Colors_Used",
            "Recursive_Calls",
            "Assignments_Tried",
            "Backtracks",
            "Forward_Prunes"
        ])

        for result in results:

            solution = result["solution"]
            stats = result["statistics"]

            writer.writerow([
                result["method"],
                result["number_of_colors"],
                solution is not None,
                (
                    len(set(solution.values()))
                    if solution is not None
                    else 0
                ),
                stats["recursive_calls"],
                stats["assignments_tried"],
                stats["backtracks"],
                stats["forward_prunes"]
            ])


# Save final assignment

def save_assignment(assignment):

    with open(
        OUTPUT_DIR / "color_assignment.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Vertex",
            "Color_Index",
            "Color_Name"
        ])

        for vertex in sorted(assignment):

            color = assignment[vertex]

            writer.writerow([
                vertex,
                color,
                get_color_name(color)
            ])


# Read integer within allowed range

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


# Create custom undirected graph

def create_custom_graph():

    n = read_integer(
        "Enter number of vertices (1-12): ",
        1,
        12
    )

    vertices = [
        chr(ord("A") + i)
        for i in range(n)
    ]

    graph = {
        vertex: []
        for vertex in vertices
    }

    print(
        "Available Vertices:",
        ", ".join(vertices)
    )

    max_edges = n * (n - 1) // 2

    edge_count = read_integer(
        "Enter number of edges: ",
        0,
        max_edges
    )

    added = 0

    print("\nEnter edges as: A B")

    while added < edge_count:

        edge = input(
            f"Edge {added + 1}: "
        ).upper().split()

        if len(edge) != 2:

            print("Enter exactly two vertices.")
            continue

        u, v = edge

        if u not in graph or v not in graph:

            print("Invalid vertex.")
            continue

        if u == v:

            print("Self-loops are not allowed.")
            continue

        if v in graph[u]:

            print("Edge already exists.")
            continue

        graph[u].append(v)
        graph[v].append(u)

        added += 1

    return graph


# Execute graph coloring experiment

def execute_experiment(graph):

    display_graph(graph)

    k = read_integer(
        "\nEnter number of available colors: ",
        1,
        len(graph)
    )

    basic_result = solve_graph_coloring(
        graph,
        k,
        optimized=False
    )

    optimized_result = solve_graph_coloring(
        graph,
        k,
        optimized=True
    )

    display_result(
        graph,
        basic_result
    )

    display_result(
        graph,
        optimized_result
    )

    print("\n" + "=" * 50)
    print("CHROMATIC NUMBER SEARCH")
    print("=" * 50)

    chromatic_number, solution, attempts = (
        find_chromatic_number(graph)
    )

    for attempt in attempts:

        status = (
            "Solution found"
            if attempt["solution"] is not None
            else "No solution"
        )

        print(
            f"{attempt['number_of_colors']} "
            f"color(s): {status}"
        )

    print(
        "\nChromatic Number:",
        chromatic_number
    )

    if solution is not None:

        print("\nMinimum Color Assignment")

        for vertex in graph:

            print(
                f"{vertex}: "
                f"{get_color_name(solution[vertex])}"
            )

        print(
            "\nValid Coloring:",
            verify_coloring(graph, solution)
        )

        visualize_graph(graph, solution)

        save_assignment(solution)

    save_comparison([
        basic_result,
        optimized_result
    ])

    print(
        "\nOutput files saved in:",
        OUTPUT_DIR
    )


# Main program

def main():

    while True:

        print("\n" + "=" * 55)
        print("GRAPH COLORING USING CSP")
        print("=" * 55)

        print("1. Use Example Graph")
        print("2. Create Custom Graph")
        print("3. Exit")

        choice = input(
            "\nEnter your choice: "
        ).strip()

        if choice == "1":

            execute_experiment(
                create_example_graph()
            )

        elif choice == "2":

            execute_experiment(
                create_custom_graph()
            )

        elif choice == "3":

            print("Program terminated.")
            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":

    main()

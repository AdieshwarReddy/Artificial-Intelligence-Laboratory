"""
Experiment 2: Depth-First Search

Recursive and iterative DFS implementations
with graph traversal and path reconstruction.
"""


# Recursive DFS

def recursive_dfs(graph, start):

    if start not in graph:
        raise ValueError("Invalid starting vertex.")

    visited = set()
    traversal = []
    parent = {start: None}

    def visit(vertex):

        visited.add(vertex)
        traversal.append(vertex)

        for neighbor in graph[vertex]:

            if neighbor not in visited:

                parent[neighbor] = vertex

                visit(neighbor)

    visit(start)

    return traversal, parent


# Iterative DFS

def iterative_dfs(graph, start):

    if start not in graph:
        raise ValueError("Invalid starting vertex.")

    visited = {start}
    traversal = [start]
    parent = {start: None}

    # Each stack frame stores a vertex
    # and an iterator over its neighbors.

    stack = [(start, iter(graph[start]))]

    while stack:

        vertex, neighbors = stack[-1]

        try:

            neighbor = next(neighbors)

        except StopIteration:

            # Backtrack after processing neighbors

            stack.pop()
            continue

        if neighbor not in visited:

            visited.add(neighbor)

            traversal.append(neighbor)

            parent[neighbor] = vertex

            stack.append(
                (neighbor, iter(graph[neighbor]))
            )

    return traversal, parent


# Reconstruct DFS tree path

def reconstruct_path(parent, start, goal):

    if goal not in parent:
        return None

    path = []
    current = goal

    while current is not None:

        path.append(current)

        current = parent[current]

    path.reverse()

    if path[0] != start:
        return None

    return path


# Example graph

def create_example_graph():

    return {

        "A": ["B", "C"],

        "B": ["A", "D", "E"],

        "C": ["A", "F"],

        "D": ["B"],

        "E": ["B", "G"],

        "F": ["C", "G"],

        "G": ["E", "F"]

    }


# Display adjacency list

def display_graph(graph):

    print("\nGraph Adjacency List")

    print("-" * 40)

    for vertex, neighbors in graph.items():

        print(
            f"{vertex}: "
            f"{', '.join(neighbors) or 'None'}"
        )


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


# Create custom graph

def create_custom_graph():

    n = read_integer(
        "Enter number of vertices: ",
        1,
        100
    )

    graph = {}

    while len(graph) < n:

        vertex = input(
            f"Vertex {len(graph) + 1}: "
        ).strip()

        if not vertex or len(vertex.split()) != 1:

            print("Enter a non-empty single-word name.")
            continue

        if vertex in graph:

            print("Vertex already exists.")
            continue

        graph[vertex] = []

    while True:

        choice = input(
            "Directed graph? (y/n): "
        ).strip().lower()

        if choice in ("y", "n"):
            break

        print("Enter y or n.")

    directed = choice == "y"

    # Self-loops are excluded.

    if directed:

        max_edges = n * (n - 1)

    else:

        max_edges = n * (n - 1) // 2

    number_of_edges = read_integer(
        "Enter number of edges: ",
        0,
        max_edges
    )

    print("\nEnter edges as: source destination")

    edges_added = 0

    while edges_added < number_of_edges:

        edge = input(
            f"Edge {edges_added + 1}: "
        ).split()

        if len(edge) != 2:

            print("Enter exactly two vertices.")
            continue

        source, destination = edge

        if source not in graph or destination not in graph:

            print("Invalid vertex.")
            continue

        if source == destination:

            print("Self-loops are not allowed.")
            continue

        if destination in graph[source]:

            print("Edge already exists.")
            continue

        graph[source].append(destination)

        if not directed:

            graph[destination].append(source)

        edges_added += 1

    return graph


# Display traversal and path

def display_results(
    method,
    traversal,
    parent,
    graph,
    start,
    goal
):

    print("\n" + "=" * 50)

    print(method)

    print("=" * 50)

    print(
        "DFS Traversal:",
        " -> ".join(traversal)
    )

    print(
        "Total Visited Vertices:",
        len(traversal)
    )

    print("\nParent Table")

    print("-" * 30)

    for vertex in graph:

        if vertex in parent:

            print(
                f"{vertex}: {parent[vertex]}"
            )

        else:

            print(
                f"{vertex}: Unreachable"
            )

    path = reconstruct_path(
        parent,
        start,
        goal
    )

    print("\nDFS Tree Path")

    if path is None:

        print(
            f"No path exists from "
            f"{start} to {goal}."
        )

    else:

        print(
            "Path:",
            " -> ".join(path)
        )

        print(
            "Path Length:",
            len(path) - 1,
            "edge(s)"
        )

        print(
            "Note: DFS does not guarantee "
            "the shortest path."
        )


# Execute experiment

def execute_dfs(graph):

    display_graph(graph)

    start = input(
        "\nEnter starting vertex: "
    ).strip()

    if start not in graph:

        print("Invalid starting vertex.")
        return

    goal = input(
        "Enter destination vertex: "
    ).strip()

    if goal not in graph:

        print("Invalid destination vertex.")
        return

    recursive_order, recursive_parent = (
        recursive_dfs(graph, start)
    )

    iterative_order, iterative_parent = (
        iterative_dfs(graph, start)
    )

    display_results(

        "RECURSIVE DFS",

        recursive_order,

        recursive_parent,

        graph,

        start,

        goal

    )

    display_results(

        "ITERATIVE DFS",

        iterative_order,

        iterative_parent,

        graph,

        start,

        goal

    )

    print("\nAlgorithm Comparison")

    print("-" * 40)

    print(
        "Same Traversal:",
        recursive_order == iterative_order
    )

    print(
        "Same Parent Tree:",
        recursive_parent == iterative_parent
    )


# Main program

def main():

    while True:

        print("\n" + "=" * 50)

        print("DEPTH-FIRST SEARCH ALGORITHM")

        print("=" * 50)

        print("1. Use Example Graph")
        print("2. Create Custom Graph")
        print("3. Exit")

        choice = input(
            "\nEnter your choice: "
        ).strip()

        if choice == "1":

            graph = create_example_graph()

            execute_dfs(graph)

        elif choice == "2":

            graph = create_custom_graph()

            execute_dfs(graph)

        elif choice == "3":

            print("Program terminated.")

            break

        else:

            print("Invalid choice. Try again.")


if __name__ == "__main__":

    main()

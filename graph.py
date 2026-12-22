graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}


def dfs(graph_data, start, visited=None):
    """Perform Depth-First Search from start and return the visited set.

    Uses graph_data.get(start, []) so missing nodes do not raise KeyError.
    Only visits nodes reachable from start.
    """
    if visited is None:
        visited = set()

    if start not in visited:
        print(start, end=" ")
        visited.add(start)

        for neighbour in graph_data.get(start, []):
            dfs(graph_data, neighbour, visited)

    return visited


if __name__ == "__main__":
    print("DFS Traversal:")
    dfs(graph, "A")
    print()

# A* ALGORITHM
metro = {
    "A": [("B", 2), ("D", 1)],
    "B": [("A", 2), ("C", 3)],
    "C": [("B", 3), ("F", 1)],
    "D": [("A", 1), ("E", 2)],
    "E": [("D", 2), ("F", 1)],
    "F": [("C", 1), ("E", 1)],
}
heuristic = {"A": 5, "B": 4, "C": 2, "D": 3, "E": 1, "F": 0}


def a_star(graph, h, start, goal):
    """Returns (path, cost) from start to goal using A*, or (None, None) if unreachable."""
    open_set = [(h[start], start, [start], 0)]  # (f, node, path, g)
    visited = set()
    while open_set:
        _, node, path, g = open_set.pop(0)
        if node in visited:
            continue
        if node == goal:
            return path, g
        visited.add(node)
        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                new_g = g + cost
                open_set.append((new_g + h[neighbour], neighbour, path + [neighbour], new_g))
        open_set.sort(key=lambda x: x[0])
    return None, None


if __name__ == "__main__":
    start, goal = "A", "F"
    path, cost = a_star(metro, heuristic, start, goal)

    if path:
        print(f"Path: {' -> '.join(path)}")
        print(f"Cost: {cost} | Stops: {len(path) - 1}")
    else:
        print("No path found")
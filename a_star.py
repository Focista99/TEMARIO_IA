# A* ALGORITHM:
metro = {
    "A": [("B", 2), ("D", 1)],
    "B": [("A", 2), ("C", 3)],
    "C": [("B", 3), ("F", 1)],
    "D": [("A", 1), ("E", 2)],
    "E": [("D", 2), ("F", 1)],
    "F": [("C", 1), ("E", 1)]
}
heuristic = {
    "A": 5,
    "B": 4,
    "C": 2,
    "D": 3,
    "E": 1,
    "F": 0
}


def a_star_shortest_path(graph, heuristic, start, destiny):
    """
    Finds the shortest path between two nodes using the A* algorithm.

    Args:
        graph (dict): Adjacency list where keys are nodes and values are
        lists of (neighbour, cost) tuples.
        heuristic (dict): Estimated cost from each node to the destination.
        start (str): Starting node.
        destiny (str): Destination node.

    Returns:
        tuple: (path as list of nodes, total cost) or (None, None) if no path found.
    """
    # (f_cost, node, path, g_cost)
    open_set = [(heuristic[start], start, [start], 0)]
    closed_set = set()  # FIX 1: track already explored nodes

    while open_set:
        _, actual_node, path, cost_so_far = open_set.pop(0)

        # FIX 2: skip if already explored
        if actual_node in closed_set:
            continue

        # FIX 3: first time destination is popped → guaranteed optimal path
        if actual_node == destiny:
            return path, cost_so_far

        closed_set.add(actual_node)

        for neighbour, edge_cost in graph[actual_node]:
            if neighbour not in closed_set:
                new_cost = cost_so_far + edge_cost
                new_path = path + [neighbour]
                f_cost = new_cost + heuristic[neighbour]
                open_set.append((f_cost, neighbour, new_path, new_cost))

        open_set.sort(key=lambda x: x[0])

    return None, None  # No path found


if __name__ == "__main__":
    start = "A"
    destiny = "F"
    path, total_cost = a_star_shortest_path(metro, heuristic, start, destiny)

    if path:
        print(f"Shortest path from {start} to {destiny}: {' -> '.join(path)}")
        print(f"Total cost: {total_cost}")
        print(f"Number of stops: {len(path) - 1}")
    else:
        print("No path found")
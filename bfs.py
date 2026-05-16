# BFS ALGORITHM: 

metro = { 
    'A': ['B', 'D'],
    'B': ['A', 'C'],
    'C': ['B', 'F'],
    'D': ['A', 'E'],
    'E': ['D', 'F'],
    'F': ['C', 'E']
}

def bfs_shortest_path(graph, start, destiny): 
    """Find the shortest path between 2 nodes in graph using BFS

    Args:
        graph (dict): The graph represented as a dictionary where
        keys are nodes and values are lists of neighbouring
        nodes.
        start (_type_): The starting node for the search.
        destiny (_type_): The destination node for the search.

    Returns:
        list: The shortest path from start to destiny, or None if no path exists.
    """
    queue = [(start, [start])]
    visited = set()
    visited.add(start)

    while queue: 
        actual_node, path = queue.pop(0)
        if actual_node == destiny: 
            return path
        for neighbour in graph[actual_node]: 
            if neighbour not in visited: 
                visited.add(neighbour)
                new_path = path + [neighbour]
                queue.append((neighbour, new_path))
    return None

if __name__ == "__main__": 
    start = "A"
    destiny = "F"
    path = bfs_shortest_path(metro, start, destiny)

    if path: 
        print("The shortest path from " + start + " to " + destiny + ":")
        print("Number of stops: " + str(len(path) - 1))
    else: 
        print("No path exists")
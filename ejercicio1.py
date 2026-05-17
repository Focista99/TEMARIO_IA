metro = { 
    "S" :  ["A", "B", "C"],
    "A": ["S", "D", "B"],
    "B": ["S", "A", "C", "E"],
    "C": ["S", "B", "F"],
    "D": ["A", "E","H"],
    "E": ["B", "D", "F", "I"],
    "F": ["C", "E", "J"],
    "H": ["D", "G"],
    "I": ["E", "G"],
    "J": ["F", "G"],
    "G": ["H", "I", "J"]
}

def bfs_shortest_path(graph, start, destiny): 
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
                queue.append((neighbour,new_path))
    return None

if __name__ == "__main__": 
    start = "S"
    destiny = "G"
    path = bfs_shortest_path(metro, start, destiny)

    if path: 
        print(f"Shortest path from {start} to {destiny}: {' -> '.join(path)}")
        print(f"Number of stops {len(path)-1}")
    else: 
        print("Path did not exist")

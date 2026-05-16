#DFS ALGORITHM

metro = {
    'A': ['B', 'D'],
    'B': ['A', 'C'],
    'C': ['B', 'F'],
    'D': ['A', 'E'],
    'E': ['D', 'F'],
    'F': ['C', 'E']
}

def dfs_shortest_path(graph, start, destiny): 
    stack = [(start, [start], {start})]
    best_path = None 
    while stack: 
        actual_node, path , visited = stack.pop()
        if actual_node == destiny: 
            if best_path is None or len(path) < len(best_path):
                best_path = path
            continue
        for neighbour in graph[actual_node]:
            if neighbour not in visited: 
                new_visited = visited | {neighbour}
                new_path = path + [neighbour]
                stack.append((neighbour, new_path, new_visited))
    return best_path

if __name__ == "__main__": 
    start = "A"
    destiny = "F"
    path = dfs_shortest_path(metro, start, destiny)
    if path:
        print(f"Shortest path from {start} to {destiny}: {' -> '.join(path)}")
        print(f"Number of stops: {len(path) -1} ")
    else: 
        print("No path found")
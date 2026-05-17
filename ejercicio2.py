metro = {
    "A": [("B", 5), ("C", 3)],
    "B": [("A", 5), ("D", 7), ("E", 4)],
    "C": [("A", 3), ("E", 6), ("H", 9)],
    "D": [("B", 7), ("I", 8)],
    "E": [("B", 4), ("C", 6), ("I", 2), ("J", 5)],
    "I": [("D", 8), ("F", 4), ("E", 2)],
    "F": [("I", 4), ("J", 6)],
    "J": [("E", 5), ("F", 6), ("H", 3)],
    "H": [("C", 9), ("J", 3)],
}

heuristic = {
    "A": 14.2,
    "B": 10.8,
    "C": 9.5,
    "D": 7.1,
    "E": 5,
    "F": 0,
    "I": 3.2,
    "H": 6.4,
    "J": 4.1
}

def a_star_shortest_path(graph,heuristic, start, destiny):
    open_set = [(heuristic[start], start, [start], 0)]
    closed_set = set()

    while open_set:
        _, actual_node , path , cost_so_far = open_set.pop(0)
        if actual_node == destiny:
            return path, cost_so_far
        if actual_node in closed_set:
            continue
        closed_set.add(actual_node)

        for neighbour, edge_cost in graph[actual_node]:
            if neighbour not in closed_set: 
                new_cost = cost_so_far + edge_cost
                new_path = path + [neighbour]
                f_cost = new_cost + heuristic[neighbour] # F = G + H 
                open_set.append((f_cost, neighbour, new_path, new_cost))
                open_set.sort(key=lambda x: x[0])
if __name__ == "__main__": 
    start = "A"
    destiny = "F"
    path, total_cost = a_star_shortest_path(metro, heuristic, start, destiny)

    if path: 
        print(f"Shortest path from {start} to {destiny} : { ' -> '.join(path)}")
        print(f"Total cost: {total_cost}")
        print(f"Number of stops: {len(path)-1}")
    

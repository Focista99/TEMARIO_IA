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


def dfs_shortest_path(graph, start, destiny):
    """
    Busca el camino más corto entre dos nodos usando DFS exhaustivo.

    Explora todos los caminos posibles sin ciclos mediante una pila y
    devuelve el de menor número de nodos. No garantiza optimalidad en
    grafos ponderados, pero sí en grafos no ponderados con igual coste
    por arista.

    Args:
        graph (dict[str, list[str]]): Grafo representado como lista de adyacencia.
        start (str): Nodo de origen.
        destiny (str): Nodo de destino.

    Returns:
        list[str] | None: Lista de nodos del camino más corto, o None si no existe.
    """
    stack = [(start, [start], {start})]
    best_path = None
    while stack:
        actual_node, path, visited = stack.pop()
        if actual_node == destiny:
            if best_path is None or len(path) < len(best_path):
                best_path = path
        else:
            for neighbour in graph[actual_node]:
                if neighbour not in visited:
                    stack.append((neighbour, path + [neighbour], visited | {neighbour}))
    return best_path


if __name__ == "__main__":
    start = "A"
    destiny = "I"
    path = dfs_shortest_path(metro, start, destiny)
    if path:
        print(f"\nCamino óptimo: {' -> '.join(path)}")
        print(f"Longitud: {len(path) - 1} pasos")
    else:
        print(f"No existe ningún camino entre '{start}' y '{destiny}'.")

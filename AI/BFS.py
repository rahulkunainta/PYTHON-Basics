def dfs_shortest_path(graph, start, goal):
    visited = set()
    shortest_path = []

    def dfs(node, path):
        nonlocal shortest_path
        visited.add(node)
        path.append(node)
        if node == goal:
            if not shortest_path or len(path) < len(shortest_path):
                shortest_path = path.copy()
        else:
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    dfs(neighbor, path)

        path.pop()
        visited.remove(node)

    dfs(start, [])
    return shortest_path

graph = {
    # 'A': ['B', 'C'],
    # 'B': ['A','D', 'E'],
    # 'C': ['A','F'],
    # 'D': ['B'],
    # 'E': ['B','F'],
    # 'F': ['C', 'E']
    
    'A': ['C', 'B'],
    'C': ['A', 'E'],
    'B': ['A','F','D'],
    'D': ['B'],
    'E': ['C','H','I'],
    'F': ['B','G'],
    'G': ['J','K'],
    'H': ['E'],
    'I': ['E'],
    'J': ['G'],
    'K': ['G']
}

shortest = dfs_shortest_path(graph, 'A', 'K')
print("Shortest path from A to K :", shortest)
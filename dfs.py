# Depth First Search (DFS) - find a path in a graph by going as deep as possible first

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E'],
}

def dfs(graph, node, goal, visited=None, path=None):
    if visited is None:
        visited = []
    if path is None:
        path = []

    visited.append(node)
    path = path + [node]

    if node == goal:
        return path, visited

    for neighbour in graph[node]:
        if neighbour not in visited:
            result, visited = dfs(graph, neighbour, goal, visited, path)
            if result:
                return result, visited

    return None, visited

path, visited = dfs(graph, 'A', 'F')
print("DFS traversal order:", " -> ".join(visited))
print("Path found from A to F:", " -> ".join(path) if path else "No path")

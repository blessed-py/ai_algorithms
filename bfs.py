# Breadth First Search (BFS) - shortest path (fewest edges) in an unweighted graph
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E'],
}

def bfs(graph, start, goal):
    queue = deque([[start]])      # queue of paths
    visited = {start}
    order = []                    # order in which nodes are expanded

    while queue:
        path = queue.popleft()
        node = path[-1]
        order.append(node)

        if node == goal:
            return path, order

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None, order

path, order = bfs(graph, 'A', 'F')
print("BFS traversal order:", " -> ".join(order))
print("Shortest path from A to F:", " -> ".join(path) if path else "No path")

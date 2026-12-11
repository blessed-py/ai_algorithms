# Best First Search (greedy) - always expands the node with the lowest heuristic value h(n)
import heapq

graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D'],
    'B': ['E', 'F'],
    'C': [],
    'D': [],
    'E': ['H'],
    'F': ['G'],
    'H': [],
    'G': [],
}

# Heuristic: estimated distance from each node to the goal 'G'
h = {'S': 13, 'A': 12, 'B': 4, 'C': 7, 'D': 3, 'E': 8, 'F': 2, 'H': 4, 'G': 0}

def best_first_search(start, goal):
    frontier = [(h[start], start, [start])]   # priority queue ordered by h(n)
    visited = set()

    while frontier:
        _, node, path = heapq.heappop(frontier)
        if node in visited:
            continue
        visited.add(node)
        print("Expanding:", node, "(h =", h[node], ")")

        if node == goal:
            return path

        for neighbour in graph[node]:
            if neighbour not in visited:
                heapq.heappush(frontier, (h[neighbour], neighbour, path + [neighbour]))

    return None

path = best_first_search('S', 'G')
print("Path found:", " -> ".join(path) if path else "No path")

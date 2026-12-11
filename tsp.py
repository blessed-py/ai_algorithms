# Travelling Salesman Problem (TSP) - exhaustive backtracking search with pruning
# Finds the shortest route that visits every city once and returns to the start.

cities = ['A', 'B', 'C', 'D']

# Distance matrix (symmetric)
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0],
]

n = len(cities)
best_cost = float('inf')
best_path = []

def tsp(path, visited, cost):
    global best_cost, best_path
    current = path[-1]

    # All cities visited: return to the starting city
    if len(path) == n:
        total = cost + dist[current][path[0]]
        if total < best_cost:
            best_cost = total
            best_path = path + [path[0]]
        return

    for nxt in range(n):
        if nxt not in visited:
            new_cost = cost + dist[current][nxt]
            if new_cost < best_cost:          # prune hopeless branches
                visited.add(nxt)
                tsp(path + [nxt], visited, new_cost)
                visited.remove(nxt)           # backtrack

tsp([0], {0}, 0)

print("Shortest route:", " -> ".join(cities[i] for i in best_path))
print("Minimum cost:", best_cost)

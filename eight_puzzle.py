# 8-Puzzle Problem using Best First Search (heuristic = Manhattan distance)
import heapq

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)   # 0 is the blank tile

def manhattan(state):
    """Sum of distances of every tile from its goal position"""
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            goal_i = GOAL.index(tile)
            total += abs(i // 3 - goal_i // 3) + abs(i % 3 - goal_i % 3)
    return total

def neighbours(state):
    """Generate every state reachable by sliding one tile into the blank"""
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            new[blank], new[r * 3 + c] = new[r * 3 + c], new[blank]
            yield tuple(new)

def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(len(tiles))
                     for j in range(i + 1, len(tiles)) if tiles[i] > tiles[j])
    return inversions % 2 == 0

def solve(start):
    frontier = [(manhattan(start), start, [start])]
    visited = set()

    while frontier:
        _, state, path = heapq.heappop(frontier)
        if state == GOAL:
            return path
        if state in visited:
            continue
        visited.add(state)
        for nxt in neighbours(state):
            if nxt not in visited:
                heapq.heappush(frontier, (manhattan(nxt), nxt, path + [nxt]))
    return None

def print_state(state):
    for i in range(0, 9, 3):
        print(" ".join(str(t) if t else "_" for t in state[i:i + 3]))
    print()

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

if not is_solvable(start):
    print("This puzzle cannot be solved.")
else:
    solution = solve(start)
    print("Solved in", len(solution) - 1, "moves:\n")
    for step, state in enumerate(solution):
        print("Step", step)
        print_state(state)

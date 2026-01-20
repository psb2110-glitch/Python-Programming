import heapq

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def best_first_search(grid, start, goal):
    rows, cols = len(grid), len(grid[0])

    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    visited = set()
    visited.add(start)

    parent = {start: None}

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current == goal:
            return reconstruct_path(parent, goal)

        for d in directions:
            next_cell = (current[0] + d[0], current[1] + d[1])

            if (0 <= next_cell[0] < rows and
                0 <= next_cell[1] < cols and
                grid[next_cell[0]][next_cell[1]] == 0 and
                next_cell not in visited):

                visited.add(next_cell)
                parent[next_cell] = current

                heuristic = manhattan_distance(next_cell, goal)
                heapq.heappush(priority_queue, (heuristic, next_cell))

    return None 


def reconstruct_path(parent, goal):
    path = []
    current = goal
    while current:
        path.append(current)
        current = parent[current]
    return path[::-1]


grid = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
treasure = (4, 4)

path = best_first_search(grid, start, treasure)

if path:
    print("Treasure found! Path:")
    print(path)
else:
    print("Treasure not found")

from collections import deque
maze = [
    [1, 1, 0, 1, 1],
    [0, 1, 0, 1, 0],
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
]
start = (0, 0)
end = (4, 4)
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def bfs_maze(maze, start, end):
    queue = deque()
    queue.append((start, [start]))
    visited = set()
    visited.add(start)
    nodes_explored = 0

    while queue:
        (x, y), path = queue.popleft()
        nodes_explored += 1

        if (x, y) == end:
            return path, nodes_explored

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]):
                if maze[nx][ny] == 1 and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))

    return None, nodes_explored
def dfs_maze(maze, start, end):
    stack = [(start, [start])]
    visited = set()
    nodes_explored = 0

    while stack:
        (x, y), path = stack.pop()
        nodes_explored += 1

        if (x, y) == end:
            return path, nodes_explored

        if (x, y) not in visited:
            visited.add((x, y))

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]):
                    if maze[nx][ny] == 1 and (nx, ny) not in visited:
                        stack.append(((nx, ny), path + [(nx, ny)]))

    return None, nodes_explored
bfs_path, bfs_nodes = bfs_maze(maze, start, end)
dfs_path, dfs_nodes = dfs_maze(maze, start, end)

print("----- BFS Result -----")
print("Shortest Path:", bfs_path)
print("Nodes Explored:", bfs_nodes)

print("\n----- DFS Result -----")
print("Path Found:", dfs_path)
print("Nodes Explored:", dfs_nodes)

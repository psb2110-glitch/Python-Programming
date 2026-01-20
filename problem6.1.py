import heapq #Used to implement priority queue
from collections import deque
# Graph Representation (Adjacency List)
# node has (neighbor, cost)
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

# UCS Implementation
def uniform_cost_search(graph, start, goal):
    # Priority queue: (total_cost, current_node, path)
    priority_queue = [(0, start, [start])]
    visited = set()

    while priority_queue:
        cost, current_node, path = heapq.heappop(priority_queue)

        if current_node in visited:
            continue

        visited.add(current_node)

        # Goal test
        if current_node == goal:
            return cost, path

        # Expand neighbors
        for neighbor, edge_cost in graph[current_node]:
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (cost + edge_cost, neighbor, path + [neighbor])
                )

    return float('inf'), []
def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        current_node, path = queue.popleft()

        if current_node == goal:
            return path

        visited.add(current_node)

        for neighbor, _ in graph[current_node]:  # Ignore cost
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))

    return []
if __name__ == "__main__":
    start_node = 'A'
    goal_node = 'D'

    # Run UCS
    ucs_cost, ucs_path = uniform_cost_search(graph, start_node, goal_node)

    print("===== Uniform Cost Search =====")
    print("Optimal Path:", ucs_path)
    print("Total Cost:", ucs_cost)

    # Run BFS
    bfs_path = bfs(graph, start_node, goal_node)

    print("\n===== Breadth First Search =====")
    print("Path:", bfs_path)
    print("Note: BFS does not consider edge weights")

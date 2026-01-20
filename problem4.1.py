import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
def create_city_graph():
    G = nx.Graph()
    edges = [
        ("A", "B"), ("A", "C"),
        ("B", "D"), ("C", "D"),
        ("C", "E"), ("D", "F"),
        ("E", "F"), ("F", "G"),
        ("E", "H"), ("H", "G")
    ]
    G.add_edges_from(edges)
    return G

def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = set([start])
    explored = 0

    while queue:
        path = queue.popleft()
        node = path[-1]
        explored += 1

        if node == goal:
            return path, explored

        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, explored

def dfs(graph, start, goal):
    stack = [[start]]
    visited = set()
    explored = 0

    while stack:
        path = stack.pop()
        node = path[-1]
        explored += 1

        if node == goal:
            return path, explored

        if node not in visited:
            visited.add(node)
            for neighbor in graph.neighbors(node):
                stack.append(path + [neighbor])

    return None, explored

def bidirectional_bfs(graph, start, goal):
    if start == goal:
        return [start], 1

    q_start = deque([[start]])
    q_goal = deque([[goal]])

    visited_start = {start: [start]}
    visited_goal = {goal: [goal]}

    explored = 0

    while q_start and q_goal:
        path = q_start.popleft()
        node = path[-1]
        explored += 1

        for neighbor in graph.neighbors(node):
            if neighbor not in visited_start:
                visited_start[neighbor] = path + [neighbor]
                q_start.append(visited_start[neighbor])

                if neighbor in visited_goal:
                    return visited_start[neighbor] + visited_goal[neighbor][::-1][1:], explored

        path = q_goal.popleft()
        node = path[-1]
        explored += 1

        for neighbor in graph.neighbors(node):
            if neighbor not in visited_goal:
                visited_goal[neighbor] = path + [neighbor]
                q_goal.append(visited_goal[neighbor])

                if neighbor in visited_start:
                    return visited_start[neighbor] + visited_goal[neighbor][::-1][1:], explored

    return None, explored

def visualize_graph(graph, path=None):
    pos = nx.spring_layout(graph)
    plt.figure(figsize=(8, 6))

    nx.draw(graph, pos, with_labels=True,
            node_color="lightblue",
            node_size=2000,
            edge_color="gray")

    if path:
        edges_in_path = list(zip(path, path[1:]))
        nx.draw_networkx_nodes(graph, pos,
                               nodelist=path,
                               node_color="orange")
        nx.draw_networkx_edges(graph, pos,
                               edgelist=edges_in_path,
                               edge_color="red",
                               width=3)

    plt.title("City Route Finder Visualization")
    plt.show()

if __name__ == "__main__":
    graph = create_city_graph()
    start_node = "A"
    goal_node = "G"

    bfs_path, bfs_explored = bfs(graph, start_node, goal_node)
    dfs_path, dfs_explored = dfs(graph, start_node, goal_node)
    bi_path, bi_explored = bidirectional_bfs(graph, start_node, goal_node)

    print("Standard BFS Path:", bfs_path)
    print("Nodes Explored (BFS):", bfs_explored)

    print("\nDFS Path:", dfs_path)
    print("Nodes Explored (DFS):", dfs_explored)

    print("\nBi-Directional BFS Path:", bi_path)
    print("Nodes Explored (Bi-BFS):", bi_explored)

    visualize_graph(graph, bi_path)
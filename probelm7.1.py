import heapq
import tkinter as tk
from tkinter import ttk
# Goal State
GOAL_STATE = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


# Heuristics
def heuristic_misplaced(state):
    return sum(
        1 for i in range(3) for j in range(3)
        if state[i][j] != 0 and state[i][j] != GOAL_STATE[i][j]
    )


def heuristic_manhattan(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            tile = state[i][j]
            if tile != 0:
                gx, gy = (tile - 1) // 3, (tile - 1) % 3
                distance += abs(i - gx) + abs(j - gy)
    return distance


# Puzzle Helpers
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j


def get_neighbors(state):
    neighbors = []
    x, y = find_blank(state)

    for dx, dy in MOVES:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [list(row) for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(tuple(tuple(r) for r in new_state))
    return neighbors


# A* Search (returns PATH + stats)
def a_star(start_state, heuristic):
    open_list = []
    heapq.heappush(open_list, (0, start_state))

    g_cost = {start_state: 0}
    parent = {start_state: None}
    nodes_explored = 0

    while open_list:
        _, current = heapq.heappop(open_list)
        nodes_explored += 1

        if current == GOAL_STATE:
            # Reconstruct path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path, len(path) - 1, nodes_explored

        for neighbor in get_neighbors(current):
            new_g = g_cost[current] + 1
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                f_cost = new_g + heuristic(neighbor)
                heapq.heappush(open_list, (f_cost, neighbor))
                parent[neighbor] = current

    return None, None, nodes_explored


# GUI Application
class PuzzleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("8-Puzzle Solver using A* Search")
        self.root.geometry("420x520")
        self.root.resizable(False, False)

        self.state = (
            (1, 2, 3),
            (4, 0, 6),
            (7, 5, 8)
        )

        self.tiles = []
        self.create_grid()
        self.create_buttons()
        self.create_info()

    def create_grid(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=20)

        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Label(
                    frame, text="", width=6, height=3,
                    font=("Arial", 20, "bold"),
                    relief="solid", borderwidth=1
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.tiles.append(row)

        self.update_grid(self.state)

    def update_grid(self, state):
        for i in range(3):
            for j in range(3):
                value = state[i][j]
                self.tiles[i][j]["text"] = "" if value == 0 else str(value)

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(
            frame, text="Solve using H1 (Misplaced Tiles)",
            command=lambda: self.solve(heuristic_misplaced)
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            frame, text="Solve using H2 (Manhattan Distance)",
            command=lambda: self.solve(heuristic_manhattan)
        ).grid(row=0, column=1, padx=5)

    def create_info(self):
        self.info = tk.Label(self.root, text="", font=("Arial", 12))
        self.info.pack(pady=10)

    def solve(self, heuristic):
        path, depth, nodes = a_star(self.state, heuristic)
        self.info.config(
            text=f"Solution Depth: {depth} | Nodes Explored: {nodes}"
        )
        self.animate(path)

    def animate(self, path, index=0):
        if index < len(path):
            self.update_grid(path[index])
            self.root.after(500, self.animate, path, index + 1)

# Main
if __name__ == "__main__":
    root = tk.Tk()
    app = PuzzleGUI(root)
    root.mainloop()

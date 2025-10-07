import numpy as np

# Maze definition (0 = free, -1 = obstacle, 1 = goal)
maze = np.array([
    [0, 0, 0, 0],
    [0, -1, 0, -1],
    [0, 0, 0, -1],
    [0, -1, 0, 1]
])

n_rows, n_cols = maze.shape
actions = [0, 1, 2, 3]  # Up, Down, Left, Right

# Q-table initialization
Q = np.zeros((n_rows, n_cols, len(actions)))

# Parameters
alpha = 0.8
gamma = 0.9
epsilon = 0.2
episodes = 500

# Helper functions
def is_valid(r, c):
    return 0 <= r < n_rows and 0 <= c < n_cols and maze[r, c] != -1

def next_state(r, c, action):
    if action == 0: r -= 1
    if action == 1: r += 1
    if action == 2: c -= 1
    if action == 3: c += 1
    if is_valid(r, c): return r, c
    return None

def reward(r, c):
    return 1 if maze[r, c] == 1 else 0

# Q-Learning
for _ in range(episodes):
    r, c = 0, 0
    while maze[r, c] != 1:
        if np.random.rand() < epsilon:
            a = np.random.choice(actions)
        else:
            a = np.argmax(Q[r, c])
        ns = next_state(r, c, a)
        if ns:
            r1, c1 = ns
            Q[r, c, a] += alpha * (reward(r1, c1) + gamma * np.max(Q[r1, c1]) - Q[r, c, a])
            r, c = r1, c1
        else:
            Q[r, c, a] -= 0.1  # penalty for invalid move

# Derive optimal path
r, c = 0, 0
path = [(r, c)]
while maze[r, c] != 1:
    a = np.argmax(Q[r, c])
    ns = next_state(r, c, a)
    if ns:
        r, c = ns
        path.append((r, c))
    else:
        break

print("Optimal Path:", path)

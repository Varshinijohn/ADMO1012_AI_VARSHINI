import numpy as np
import random

# Frozen Lake Grid (S=0,F=1,H=-1,G=2)
lake = np.array([
    [0,1,1,1],
    [1,-1,1,-1],
    [1,1,1,-1],
    [-1,1,1,2]
])

n_rows, n_cols = lake.shape
n_states = n_rows * n_cols
actions = [0,1,2,3]  # Up, Down, Left, Right

# Q-Table initialization
Q = np.zeros((n_states, len(actions)))

# Parameters
alpha = 0.8
gamma = 0.95
epsilon = 0.2
episodes = 1000

# Helper functions
def state_to_pos(state):
    return divmod(state, n_cols)

def pos_to_state(pos):
    return pos[0]*n_cols + pos[1]

def is_valid(r,c):
    return 0<=r<n_rows and 0<=c<n_cols and lake[r,c]!=-1

def next_state(state, action):
    r,c = state_to_pos(state)
    if action==0: r-=1
    if action==1: r+=1
    if action==2: c-=1
    if action==3: c+=1
    if is_valid(r,c):
        return pos_to_state((r,c))
    return state  # Invalid move stays in same state

def reward(state):
    r,c = state_to_pos(state)
    return 1 if lake[r,c]==2 else 0

# Q-Learning
for ep in range(episodes):
    state = 0  # Start state
    done = False
    while not done:
        if random.uniform(0,1)<epsilon:
            action = random.choice(actions)
        else:
            action = np.argmax(Q[state])
        ns = next_state(state, action)
        Q[state, action] += alpha * (reward(ns) + gamma*np.max(Q[ns]) - Q[state, action])
        state = ns
        if reward(state)==1:
            done = True

# Extract optimal path
state = 0
path = [state]
while reward(state)==0:
    action = np.argmax(Q[state])
    state = next_state(state, action)
    path.append(state)

print("Optimal Path (states):", path)

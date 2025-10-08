import numpy as np

# Activation function
def tanh(x):
    return np.tanh(x)

# Sample input sequence (e.g., 0.1, 0.2, 0.3 → predict next)
X = np.array([[0.1], [0.2], [0.3]])
Y = np.array([[0.2], [0.3], [0.4]])

# Initialize weights and biases
Wxh = np.random.randn(1, 5)   # Input to hidden
Whh = np.random.randn(5, 5)   # Hidden to hidden
Why = np.random.randn(5, 1)   # Hidden to output
bh = np.zeros((1, 5))
by = np.zeros((1, 1))

# Forward propagation
h_prev = np.zeros((1, 5))
print("RNN Output Predictions:\n")

for t in range(len(X)):
    h_prev = tanh(np.dot(X[t], Wxh) + np.dot(h_prev, Whh) + bh)
    y_pred = np.dot(h_prev, Why) + by
    print(f"Input: {X[t][0]:.1f} → Predicted: {y_pred[0][0]:.3f}")

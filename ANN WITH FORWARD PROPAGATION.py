import numpy as np

# Sigmoid activation function
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Input data (4 samples, 2 features)
X = np.array([[0,0], [0,1], [1,0], [1,1]])

# Weights and biases
W1 = np.random.rand(2, 2)  # Input → Hidden
b1 = np.random.rand(1, 2)
W2 = np.random.rand(2, 1)  # Hidden → Output
b2 = np.random.rand(1, 1)

# Forward Propagation
Z1 = np.dot(X, W1) + b1
A1 = sigmoid(Z1)
Z2 = np.dot(A1, W2) + b2
A2 = sigmoid(Z2)

print("Hidden Layer Output:\n", A1)
print("Final Output:\n", A2)

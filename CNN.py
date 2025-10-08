import numpy as np

# Sample 5x5 grayscale image
image = np.array([
    [1, 2, 0, 1, 0],
    [0, 1, 2, 2, 1],
    [1, 2, 1, 0, 0],
    [2, 0, 1, 2, 1],
    [1, 1, 2, 1, 0]
])

# 3x3 convolution filter
kernel = np.array([
    [1, 0, -1],
    [1, 0, -1],
    [1, 0, -1]
])

# Convolution
conv = np.zeros((3,3))
for i in range(3):
    for j in range(3):
        conv[i,j] = np.sum(image[i:i+3, j:j+3] * kernel)

# ReLU activation
relu = np.maximum(conv, 0)

# Max pooling (2x2)
pooled = np.array([
    [np.max(relu[0:2,0:2]), np.max(relu[0:2,1:3])],
    [np.max(relu[1:3,0:2]), np.max(relu[1:3,1:3])]
])

# Flatten + simple fully connected output
flatten = pooled.flatten()
weights = np.random.rand(flatten.size)
output = np.dot(flatten, weights)

print("Convolution Output:\n", conv)
print("\nAfter ReLU:\n", relu)
print("\nAfter Pooling:\n", pooled)
print("\nFinal Output (Classification Score):", round(output, 2))

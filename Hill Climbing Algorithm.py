import random

# Function to maximize
def f(x):
    return -(x - 3) ** 2 + 9

# Hill Climbing Algorithm
def hill_climbing(max_iterations=1000, step_size=0.1):
    # Step 1: Start with random solution
    current_x = random.uniform(-10, 10)
    current_value = f(current_x)

    print(f"Initial solution: x = {current_x:.4f}, f(x) = {current_value:.4f}")

    for i in range(max_iterations):
        # Step 2: Generate a neighbor
        neighbor_x = current_x + random.uniform(-step_size, step_size)
        neighbor_value = f(neighbor_x)

        # Step 3: If better, move to neighbor
        if neighbor_value > current_value:
            current_x, current_value = neighbor_x, neighbor_value
            print(f"Iteration {i+1}: x = {current_x:.4f}, f(x) = {current_value:.4f}")

    return current_x, current_value


# Run the algorithm
if __name__ == "__main__":
    best_x, best_value = hill_climbing()
    print("\nFinal Solution:")
    print(f"x = {best_x:.4f}, f(x) = {best_value:.4f}")

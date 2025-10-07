import math
import random

# Objective function
def objective_function(x):
    return x**2

# Generate a neighbor
def neighbor(x, step_size=1.0):
    return x + random.uniform(-step_size, step_size)

# Simulated Annealing function
def simulated_annealing(objective, initial_solution, initial_temp, alpha, max_iter):
    current_solution = initial_solution
    best_solution = current_solution
    current_temp = initial_temp

    for i in range(max_iter):
        new_solution = neighbor(current_solution)
        delta_e = objective(new_solution) - objective(current_solution)

        # Accept new solution if better or with probability
        if delta_e < 0 or random.uniform(0, 1) < math.exp(-delta_e / current_temp):
            current_solution = new_solution

        # Update best solution
        if objective(current_solution) < objective(best_solution):
            best_solution = current_solution

        # Cool down
        current_temp *= alpha

    return best_solution, objective(best_solution)

# Parameters
initial_solution = random.uniform(-10, 10)
initial_temp = 1000
alpha = 0.95
max_iter = 1000

# Run Simulated Annealing
best_sol, best_val = simulated_annealing(objective_function, initial_solution, initial_temp, alpha, max_iter)

print(f"Best Solution: {best_sol}")
print(f"Objective Value at Best Solution: {best_val}")

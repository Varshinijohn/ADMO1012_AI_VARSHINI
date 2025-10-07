import random

# Objective function
def fitness(x):
    return x**2

# Create initial population
def create_population(size, lower_bound, upper_bound):
    return [random.uniform(lower_bound, upper_bound) for _ in range(size)]

# Selection (Roulette Wheel)
def select(population):
    fitness_values = [fitness(ind) for ind in population]
    total_fitness = sum(fitness_values)
    probabilities = [f/total_fitness for f in fitness_values]
    selected = random.choices(population, probabilities, k=2)
    return selected

# Crossover (Single Point)
def crossover(parent1, parent2):
    alpha = random.random()
    child1 = alpha*parent1 + (1-alpha)*parent2
    child2 = alpha*parent2 + (1-alpha)*parent1
    return child1, child2

# Mutation
def mutate(individual, mutation_rate=0.1, lower_bound=0, upper_bound=31):
    if random.random() < mutation_rate:
        individual += random.uniform(-1, 1)
        individual = max(min(individual, upper_bound), lower_bound)
    return individual

# Genetic Algorithm
def genetic_algorithm(pop_size=10, generations=50, lower_bound=0, upper_bound=31):
    population = create_population(pop_size, lower_bound, upper_bound)

    for gen in range(generations):
        new_population = []
        for _ in range(pop_size//2):
            parent1, parent2 = select(population)
            child1, child2 = crossover(parent1, parent2)
            child1 = mutate(child1, lower_bound=lower_bound, upper_bound=upper_bound)
            child2 = mutate(child2, lower_bound=lower_bound, upper_bound=upper_bound)
            new_population.extend([child1, child2])
        population = new_population

    # Return best individual
    best_individual = max(population, key=fitness)
    return best_individual, fitness(best_individual)

# Run GA
best, best_fitness = genetic_algorithm()
print("Best Solution:", best)
print("Fitness of Best Solution:", best_fitness)

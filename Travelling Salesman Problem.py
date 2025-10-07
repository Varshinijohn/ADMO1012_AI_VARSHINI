import math

# Function to calculate distance between two cities
def distance(city1, city2):
    return math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)

# Nearest Neighbor TSP
def tsp_nearest_neighbor(cities):
    n = len(cities)
    visited = [False] * n
    path = []
    
    # Start from the first city
    current_city = 0
    path.append(current_city)
    visited[current_city] = True
    total_distance = 0

    for _ in range(n - 1):
        nearest_city = None
        min_dist = float('inf')
        for i in range(n):
            if not visited[i]:
                d = distance(cities[current_city], cities[i])
                if d < min_dist:
                    min_dist = d
                    nearest_city = i
        path.append(nearest_city)
        visited[nearest_city] = True
        total_distance += min_dist
        current_city = nearest_city

    # Return to starting city
    total_distance += distance(cities[current_city], cities[path[0]])
    path.append(path[0])  # complete the tour

    return path, total_distance

# Example cities as (x, y) coordinates
cities = [(0, 0), (2, 5), (5, 2), (6, 6), (8, 3)]

# Solve TSP
path, total_dist = tsp_nearest_neighbor(cities)
print("Tour Path (city indices):", path)
print("Total Distance:", total_dist)

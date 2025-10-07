from collections import deque, defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)  # undirected graph

    def bfs_shortest_path(self, start):
        visited = set()
        distance = {node: float('inf') for node in self.graph}
        queue = deque([start])
        visited.add(start)
        distance[start] = 0

        while queue:
            node = queue.popleft()
            for neighbor in self.graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    distance[neighbor] = distance[node] + 1

        return distance

# Example usage
g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(1, 3)
g.add_edge(2, 3)

distances = g.bfs_shortest_path(0)
print("Shortest distances from node 0:", distances)

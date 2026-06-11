from heapq import heappop, heappush
from math import inf


def dijkstra(graph, start):
    """Return shortest distances and previous nodes from start.

    graph format:
        {
            "A": [("B", 4), ("C", 2)],
            "B": [("C", 1)],
        }
    """
    distances = {node: inf for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0

    queue = [(0, start)]
    while queue:
        current_distance, current = heappop(queue)
        if current_distance > distances[current]:
            continue

        for neighbor, weight in graph[current]:
            if weight < 0:
                raise ValueError("Dijkstra cannot handle negative edge weights")

            new_distance = current_distance + weight
            if new_distance < distances.get(neighbor, inf):
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heappush(queue, (new_distance, neighbor))

    return distances, previous


def build_path(previous, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = previous.get(current)
    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("B", 1), ("D", 8), ("E", 10)],
        "D": [("E", 2)],
        "E": [],
    }

    start = "A"
    target = "E"
    distances, previous = dijkstra(graph, start)

    print(f"Shortest distance from {start} to {target}: {distances[target]}")
    print("Path:", " -> ".join(build_path(previous, target)))

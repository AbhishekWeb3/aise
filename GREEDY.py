import heapq

def greedy(graph, start, goal, heuristic):

    heap = []
    heapq.heappush(heap, (heuristic[start], start, [start]))

    visited = set()

    while heap:

        h, node, path = heapq.heappop(heap)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path

        for neighbor in graph[node]:

            if neighbor not in visited:

                heapq.heappush(heap, (heuristic[neighbor], neighbor, path + [neighbor]))

    return None


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': ['H'],
    'F': [],
    'G': [],
    'H': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 4,
    'E': 2,
    'F': 3,
    'G': 6,
    'H': 0
}

start = 'A'
goal = 'H'

path = greedy(graph, start, goal, heuristic)

if path:
    print("Path found:", " -> ".join(path))
else:
    print("No path found.")



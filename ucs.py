import heapq

def ucs(graph, start, goal):

    heap = []
    heapq.heappush(heap, (0, start, [start]))

    visited = set()

    while heap:

        cost, node, path = heapq.heappop(heap)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return cost, path

        for neighbor, edge_cost in graph[node]:

            if neighbor not in visited:

                total_cost = cost + edge_cost

                heapq.heappush(heap, (total_cost, neighbor, path + [neighbor]))

    return None


graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('A', 2), ('D', 3), ('E', 5)],
    'C': [('A', 4), ('F', 2)],
    'D': [('B', 3)],
    'E': [('B', 5), ('F', 1)],
    'F': [('C', 2), ('E', 1)]
}

start = 'A'
goal = 'F'

result = ucs(graph, start, goal)
print(result)
# if result:
#     cost, path = result
#     print("Shortest Cost:", cost)
#     print("Path:", " -> ".join(path))
# else:
#     print("No path found.")


import heapq

def a_star(graph, start, goal, heuristic):

    heap = []
    heapq.heappush(heap, (heuristic[start], 0, start, [start]))

    g_cost = {start: 0}

    while heap:

        f, cost, node, path = heapq.heappop(heap)

        if cost != g_cost[node]:
            continue

        if node == goal:
            return cost, path

        for neighbor, edge_cost in graph[node]:

            new_cost = cost + edge_cost

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:

                g_cost[neighbor] = new_cost

                f_cost = new_cost + heuristic[neighbor]

                heapq.heappush(heap, (f_cost, new_cost, neighbor, path + [neighbor]))

    return None


graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('F', 2)],
    'D': [('G', 4)],
    'E': [('G', 1)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 4,
    'E': 1,
    'F': 3,
    'G': 0
}

result = a_star(graph, 'A', 'G', heuristic)

if result:
    cost, path = result
    print("A* Cost:", cost)
    print("A* Path:", " -> ".join(path))
else:
    print("No path found.")

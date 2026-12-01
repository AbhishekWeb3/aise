def is_safe(vertex, color):
    for neighbor in adj[vertex]:
        if colors[neighbor] == color:
            return False
    return True


def solve(vertex):
    if vertex == n:
        return True

    for color in range(1, m + 1):
        if is_safe(vertex, color):
            colors[vertex] = color

            if solve(vertex + 1):
                return True

            colors[vertex] = 0

    return False


def graph_coloring(adj, m):
    global colors
    n = len(adj)
    colors = [0] * n

    if solve(0):
        print("\nValid Coloring:")
        for i in range(n):
            print("Vertex", i, "-> Color", colors[i])
    else:
        print("\nNo valid coloring exists.")


n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))
m = int(input("Enter number of colors: "))

# GRAPH MAKING 
adj = [[] for _ in range(n)]

print("\nEnter edges (u v):")

for i in range(e):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

print("\nAdjacency List:")

for i in range(n):
    print(i, "->", adj[i])

graph_coloring(adj, m)
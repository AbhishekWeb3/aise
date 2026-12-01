from collections import deque

def bfs(start):
    q = deque()
    visited = [False] * n

    q.append(start)
    visited[start] = True

    while q:
        node = q.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                q.append(neighbor)

def dfs(node, visited):
    visited[node] = True
    print(node, end=" ")

    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(neighbor, visited)





n = int(input("Enter no. of vertices: ")) 
m = int(input("Enter no. of edges: "))
# creating empty lists inside another lists
graph = []
for i in range(n):
    graph.append([])

for _ in range(m):
    u = int(input("Enter starting vertex: "))
    v = int(input("Enter ending vertex: "))
    graph[u].append(v)
    graph[v].append(u)

print("Adjacency List:", graph)

print("BFS Traversal:")
bfs(0)

print("\nDFS Traversal:")
visited = [False] * n
dfs(0, visited)
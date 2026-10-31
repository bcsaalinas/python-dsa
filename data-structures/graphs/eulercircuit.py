from collections import defaultdict

n = int(input())
graph = defaultdict(set)
degree = defaultdict(int)

for e in range(n):
    u, v = input().split()
    graph[u].add(v)
    graph[v].add(u)
    degree[u] += 1
    degree[v] += 1

odd_degree_count = 0
for node in graph:
    if degree[node] % 2 != 0:
        odd_degree_count += 1


if odd_degree_count == 0:
    print("Tiene circuito euleriano")
elif odd_degree_count == 2:
    print("Tiene camino euleriano")
else:
    print("No tiene camino euleriano")

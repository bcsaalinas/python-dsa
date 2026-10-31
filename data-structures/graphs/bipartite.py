from collections import defaultdict
from collections import deque
import sys


def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    rows = []
    idx = 1
    for i in range(n):
        if idx >= len(data):
            rows.append("")
        else:
            rows.append(data[idx].strip())
        idx += 1

    graph = [[] for _ in range(n)]
    for i in range(n):
        row = rows[i].replace(" ", "")
        if len(row) < n:
            row = row.ljust(n, "0")
        for j, ch in enumerate(row[:n]):
            if ch == "1" and i != j:
                graph[i].append(j)
                graph[j].append(i)

    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        dq = deque([start])
        color[start] = 0
        while dq:
            u = dq.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    dq.append(v)
                elif color[v] == color[u]:
                    print("NO")
                    return

    print("SI")


if __name__ == "__main__":
    main()

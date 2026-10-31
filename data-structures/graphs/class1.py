grafo = {(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)}


def hay_relacion(a, b):
    for i in grafo:
        print(grafo)
        if a in i and b in i:
            return True
    return False


print(hay_relacion(3, 2))


neighbor_graph = {1: [2, 5], 2: [1, 3], 3: [2, 4], 4: [3, 5], 5: [4, 1]}

import heapq

cidades = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T'
]

rotas = [
    ('A', 'B', 4), ('A', 'C', 2), ('B', 'D', 5),
    ('C', 'D', 1), ('C', 'E', 3), ('D', 'E', 6), ('B', 'E', 7),
    ('F', 'G', 2), ('F', 'H', 8), ('G', 'H', 3),
    ('G', 'I', 4), ('H', 'J', 5), ('I', 'J', 1), ('F', 'J', 9),
    ('K', 'L', 3), ('K', 'M', 6), ('L', 'N', 2),
    ('M', 'N', 4), ('M', 'O', 5), ('N', 'O', 1), ('L', 'O', 7),
    ('P', 'Q', 4), ('P', 'R', 2), ('Q', 'S', 3),
    ('R', 'S', 5), ('R', 'T', 1), ('S', 'T', 6), ('Q', 'T', 7),
    ('E', 'F', 8), ('J', 'K', 9), ('O', 'P', 10)
]


def kruskal(cidades, rotas):
    rotas = sorted(rotas, key=lambda x: x[2])
    grupo = {c: c for c in cidades}

    def encontrar(cidade):
        while grupo[cidade] != cidade:
            cidade = grupo[cidade]
        return cidade

    mst = []

    for origem, destino, peso in rotas:
        raiz_origem = encontrar(origem)
        raiz_destino = encontrar(destino)

        if raiz_origem != raiz_destino:
            mst.append((origem, destino, peso))
            grupo[raiz_destino] = raiz_origem

    return mst


def prim(cidades, rotas, inicio='A'):
    adj = {c: [] for c in cidades}

    for origem, destino, peso in rotas:
        adj[origem].append((peso, destino))
        adj[destino].append((peso, origem))

    visitados = set()
    heap = [(0, inicio, None)]
    mst = []

    while heap:
        peso, cidade_atual, cidade_anterior = heapq.heappop(heap)

        if cidade_atual in visitados:
            continue

        visitados.add(cidade_atual)

        if cidade_anterior:
            mst.append((cidade_anterior, cidade_atual, peso))

        for novo_peso, vizinho in adj[cidade_atual]:
            if vizinho not in visitados:
                heapq.heappush(heap, (novo_peso, vizinho, cidade_atual))

    return mst


def peso_total(mst):
    return sum(peso for _, _, peso in mst)


mst_kruskal = kruskal(cidades, rotas)
mst_prim = prim(cidades, rotas)

print("Kruskal:")
for origem, destino, peso in mst_kruskal:
    print(f"{origem} - {destino} (peso {peso})")
print("Peso total:", peso_total(mst_kruskal))

print("\nPrim:")
for origem, destino, peso in mst_prim:
    print(f"{origem} - {destino} (peso {peso})")
print("Peso total:", peso_total(mst_prim))

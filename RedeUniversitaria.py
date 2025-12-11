from collections import deque

# Grafo não direcionado e não ponderado
rede_universitaria = {
    'A': ['B', 'H', 'J'],
    'B': ['A', 'E', 'F', 'L'],
    'C': ['D', 'G', 'I', 'M'],
    'D': ['C', 'F', 'O'],
    'E': ['B', 'K', 'N'],
    'F': ['B', 'D', 'J', 'L'],
    'G': ['C', 'I', 'M'],
    'H': ['A', 'N', 'J'],
    'I': ['C', 'G', 'M'],
    'J': ['A', 'F', 'H'],
    'K': ['E', 'L', 'O'],
    'L': ['B', 'F', 'K', 'O'],
    'M': ['C', 'G', 'I', 'N'],
    'N': ['E', 'H', 'M'],
    'O': ['D', 'K', 'L']
}

# ---------- FUNÇÃO: MENOR CAMINHO (BFS) ----------


def menor_caminho_bfs(grafo, inicio, fim):
    fila = deque([[inicio]])
    visitados = set()

    while fila:
        caminho = fila.popleft()
        vertice = caminho[-1]

        if vertice == fim:
            return caminho

        if vertice not in visitados:
            for vizinho in grafo[vertice]:
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                fila.append(novo_caminho)
            visitados.add(vertice)
    return None

# ---------- FUNÇÃO: MAIOR CAMINHO (DFS) ----------


def maior_caminho_dfs(grafo, inicio, fim, caminho=None, visitados=None):
    if caminho is None:
        caminho = []
    if visitados is None:
        visitados = set()

    caminho = caminho + [inicio]
    visitados.add(inicio)

    if inicio == fim:
        return caminho

    caminhos_possiveis = []
    for vizinho in grafo[inicio]:
        if vizinho not in visitados:
            novo_caminho = maior_caminho_dfs(
                grafo, vizinho, fim, caminho, visitados.copy())
            if novo_caminho:
                caminhos_possiveis.append(novo_caminho)

    if not caminhos_possiveis:
        return None

    return max(caminhos_possiveis, key=len)


menor = menor_caminho_bfs(rede_universitaria, 'A', 'O')
maior = maior_caminho_dfs(rede_universitaria, 'A', 'O')

print(" REDE UNIVERSITÁRIA")
print("Menor caminho (A → O):", " → ".join(menor), "| Hops:", len(menor)-1)
print("Maior caminho (A → O):", " → ".join(maior), "| Hops:", len(maior)-1)

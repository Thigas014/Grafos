from collections import deque

# Grafo não direcionado e não ponderado
rede_corporativa = {
    'R1':  ['R2', 'R9', 'R14', 'R15'],
    'R2':  ['R1', 'R3', 'R4', 'R6'],
    'R3':  ['R2', 'R4', 'R14'],
    'R4':  ['R2', 'R3', 'R5', 'R7'],
    'R5':  ['R4', 'R6', 'R8'],
    'R6':  ['R2', 'R5', 'R7', 'R10'],
    'R7':  ['R4', 'R6', 'R8', 'R11'],
    'R8':  ['R5', 'R7', 'R9', 'R12'],
    'R9':  ['R1', 'R8', 'R13'],
    'R10': ['R6', 'R11', 'R15'],
    'R11': ['R7', 'R10', 'R12'],
    'R12': ['R8', 'R11', 'R13'],
    'R13': ['R9', 'R12', 'R14'],
    'R14': ['R1', 'R3', 'R13', 'R15'],
    'R15': ['R1', 'R10', 'R14']
}

# ---------- MENOR CAMINHO (BFS) ----------


def menor_caminho_bfs(grafo, inicio, fim, evitar=None):
    fila = deque([[inicio]])
    visitados = set()

    while fila:
        caminho = fila.popleft()
        vertice = caminho[-1]

        if vertice == fim:
            return caminho

        if vertice not in visitados:
            for vizinho in grafo[vertice]:
                if vizinho != evitar:
                    novo_caminho = list(caminho)
                    novo_caminho.append(vizinho)
                    fila.append(novo_caminho)
            visitados.add(vertice)
    return None

# ---------- MAIOR CAMINHO (DFS) ----------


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


menor_normal = menor_caminho_bfs(rede_corporativa, 'R15', 'R13')
menor_evitar = menor_caminho_bfs(rede_corporativa, 'R15', 'R13', evitar='R14')
maior_rede = maior_caminho_dfs(rede_corporativa, 'R15', 'R13')

# ---------- RESULTADOS ----------
print("REDE CORPORATIVA\n")

print("Menor caminho (SEM restrição):")
print(" → ".join(menor_normal), "| Hops:", len(menor_normal)-1)

print("\n Menor caminho (EVITANDO R14):")
print(" → ".join(menor_evitar), "| Hops:", len(menor_evitar)-1)

print("\nMaior caminho:")
print(" → ".join(maior_rede), "| Hops:", len(maior_rede)-1)

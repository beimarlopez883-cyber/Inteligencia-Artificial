import time
import random
import heapq
import csv
from collections import deque, defaultdict
SIZE = 20
OBSTACLE_PROB = 0.2
RUNS = 10

start = (0, 0)
goal = (SIZE-1, SIZE-1)

# =============================
# GENERAR MAPA
# =============================
def generar_mapa():
    grid = []
    for i in range(SIZE):
        row = []
        for j in range(SIZE):
            if random.random() < OBSTACLE_PROB:
                row.append(1)
            else:
                row.append(0)
        grid.append(row)

    grid[0][0] = 0
    grid[goal[0]][goal[1]] = 0
    return grid

# =============================
# VECINOS VALIDOS
# =============================
def vecinos(grid, nodo):
    x, y = nodo
    moves = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    validos = []

    for nx, ny in moves:
        if 0 <= nx < SIZE and 0 <= ny < SIZE:
            if grid[nx][ny] == 0:
                validos.append((nx, ny))

    return validos

# =============================
# BFS
# =============================
def bfs(grid):
    queue = deque([(start, 0)])
    visitados = set()

    while queue:
        nodo, dist = queue.popleft()

        if nodo == goal:
            return dist

        if nodo in visitados:
            continue

        visitados.add(nodo)

        for v in vecinos(grid, nodo):
            queue.append((v, dist+1))

    return -1

# =============================
# DFS
# =============================
def dfs(grid):
    stack = [(start, 0)]
    visitados = set()

    while stack:
        nodo, dist = stack.pop()

        if nodo == goal:
            return dist

        if nodo in visitados:
            continue

        visitados.add(nodo)

        for v in vecinos(grid, nodo):
            stack.append((v, dist+1))

    return -1

# =============================
# DIJKSTRA
# =============================
def dijkstra(grid):
    heap = [(0, start)]
    visitados = set()

    while heap:
        dist, nodo = heapq.heappop(heap)

        if nodo == goal:
            return dist

        if nodo in visitados:
            continue

        visitados.add(nodo)

        for v in vecinos(grid, nodo):
            heapq.heappush(heap, (dist+1, v))

    return -1

# =============================
# A*
# =============================
def heuristica(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(grid):
    heap = [(0, 0, start)]
    visitados = set()

    while heap:
        f, g, nodo = heapq.heappop(heap)

        if nodo == goal:
            return g

        if nodo in visitados:
            continue

        visitados.add(nodo)

        for v in vecinos(grid, nodo):
            nuevo_g = g + 1
            nuevo_f = nuevo_g + heuristica(v, goal)
            heapq.heappush(heap, (nuevo_f, nuevo_g, v))

    return -1

# =============================
# BENCHMARK
# =============================
algoritmos = {
    "BFS": bfs,
    "DFS": dfs,
    "Dijkstra": dijkstra,
    "A*": astar
}

resultados = []

print("Ejecutando pruebas...\n")

for run in range(RUNS):
    grid = generar_mapa()

    for nombre, func in algoritmos.items():
        inicio = time.time()
        distancia = func(grid)
        fin = time.time()

        tiempo = fin - inicio

        resultados.append([nombre, tiempo, distancia, run])

        print(f"Run {run} | {nombre} | Tiempo: {tiempo:.6f}s | Distancia: {distancia}")

# =============================
# GUARDAR CSV
# =============================
with open("resultados.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Algoritmo", "Tiempo", "Distancia", "Run"])
    writer.writerows(resultados)

print("\n✅ Resultados guardados en resultados.csv")

# =============================
# ANALISIS MANUAL
# =============================
tiempos = defaultdict(list)

for fila in resultados:
    nombre = fila[0]
    tiempo = fila[1]
    tiempos[nombre].append(tiempo)

print("\n📊 PROMEDIOS DE TIEMPO:")

for alg in tiempos:
    promedio = sum(tiempos[alg]) / len(tiempos[alg])
    print(f"{alg}: {promedio:.6f} segundos")
import heapq

def dijkstra(graph, start, goal):
    pq = [(0, start, [start])]

    jarakTerpendek ={
        node: float('inf')
        for node in graph
    }

    jarakTerpendek[start] = 0
    expanded_nodes = 0
    bestJalur = None
    bestCost = float('inf')

    while pq:
        biayaSekarang, simpulSekarang, jalurSekarang = heapq.heappop(pq)
        expanded_nodes += 1

        if simpulSekarang == goal:
            if biayaSekarang < bestCost:
                bestCost  = biayaSekarang
                bestJalur = jalurSekarang

        for tujuan, bobot in graph[simpulSekarang].items():
            totalBiaya = biayaSekarang + bobot
            if totalBiaya < jarakTerpendek[tujuan]:
                jarakTerpendek[tujuan] = totalBiaya
                heapq.heappush( pq, ( totalBiaya, tujuan, jalurSekarang + [tujuan]))
    return bestJalur, bestCost, expanded_nodes
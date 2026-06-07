import heapq

def ucs(graph, start, goal):
    pq = [(0, start, [start])]

    dikunjungi = set()
    expanded_nodes = 0

    while pq:
        biayaSekarang, simpulSekarang, jalurSekarang = heapq.heappop(pq)
        expanded_nodes += 1

        if simpulSekarang == goal:
            return jalurSekarang, biayaSekarang, expanded_nodes
        if simpulSekarang in dikunjungi:
            continue

        dikunjungi.add(simpulSekarang)

        for tujuan, bobot in graph[simpulSekarang].items():
            if tujuan not in dikunjungi:
                heapq.heappush( pq, (biayaSekarang + bobot, tujuan, jalurSekarang + [tujuan]))
    return None, float('inf'), expanded_nodes
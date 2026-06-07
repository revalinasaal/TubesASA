import heapq

def gbfs(graph, heuristics, start, goal):
    pq = [(heuristics[start], start, 0, [start])]

    dikunjungi = set()
    expanded_nodes = 0

    while pq:
        nilaiHeuristik, simpulSekarang, biayaSekarang, jalurSekarang = heapq.heappop(pq)
        expanded_nodes += 1

        if simpulSekarang == goal:
            return jalurSekarang, biayaSekarang, expanded_nodes
        if simpulSekarang in dikunjungi:
            continue

        dikunjungi.add(simpulSekarang)

        for tujuan, bobot in graph[simpulSekarang].items():
            if tujuan not in dikunjungi:
                heapq.heappush(
                    pq,
                    (
                        heuristics[tujuan],
                        tujuan,
                        biayaSekarang + bobot,
                        jalurSekarang + [tujuan]
                    )
                )
    return None, float('inf'), expanded_nodes
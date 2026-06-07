import heapq

def a_star(graph, heuristics, start, goal):
    pq = [(heuristics[start], 0, start, [start])]

    dikunjungi = set()
    expanded_nodes = 0

    while pq:
        fCost, gCost, simpulSekarang, jalurSekarang = heapq.heappop(pq)
        expanded_nodes += 1

        if simpulSekarang == goal:
            return jalurSekarang, gCost, expanded_nodes
        if simpulSekarang in dikunjungi:
            continue

        dikunjungi.add(simpulSekarang)

        for tujuan, bobot in graph[simpulSekarang].items():
            if tujuan not in dikunjungi:
                biayaBaru = gCost + bobot
                estimasiBiaya = biayaBaru + heuristics[tujuan]
                heapq.heappush(
                    pq,
                    (
                        estimasiBiaya,
                        biayaBaru,
                        tujuan,
                        jalurSekarang + [tujuan]
                    )
                )
    return None, float('inf'), expanded_nodes
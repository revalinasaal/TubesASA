from DataGraf import graph, heuristics

from Algorithm.dijkstra import dijkstra
from Algorithm.UCS import ucs
from Algorithm.GBFS import gbfs
from Algorithm.AStar import a_star

import time

simpulAwal = "Kel.Semarang Tengah"
simpulTujuan = "Kel.Semarang Utara"

algoritma ={
    "Dijkstra": lambda: dijkstra(
        graph,
        simpulAwal,
        simpulTujuan
    ),

    "Uniform Cost Search (UCS)": lambda: ucs(
        graph,
        simpulAwal,
        simpulTujuan
    ),

    "Greedy Best First Search (GBFS)": lambda: gbfs(
        graph,
        heuristics,
        simpulAwal,
        simpulTujuan
    ),

    "A*": lambda: a_star(
        graph,
        heuristics,
        simpulAwal,
        simpulTujuan
    )
}

print("SIMULASI DISTRIBUSI LOGISTIK VAKSIN KOTA SEMARANG")
print("/"*75)

hasilEksperimen = []

for namaAlgoritma, jalankanAlgoritma in algoritma.items():
    waktuMulai = time.perf_counter()
    jalur, biaya, expanded_nodes = jalankanAlgoritma()
    waktuSelesai = time.perf_counter()
    waktuEksekusi = (waktuSelesai - waktuMulai)*1000

    hasilEksperimen.append([
        namaAlgoritma,
        biaya,
        expanded_nodes,
        waktuEksekusi
    ])

    print(f"   Algoritma       : {namaAlgoritma}")
    print(f"   Jalur Terpilih  : {'->'.join(jalur)}")
    print(f"   Total Bobot     : {biaya}")
    print(f"   Expanded Nodes  : {expanded_nodes}")
    print(f"   Waktu Eksekusi  : {waktuEksekusi:.4f} ms")

    print("-" *75)

print("\nRINGKASAN HASIL PENGUJIAN")
print("/" * 75)

for data in hasilEksperimen:
    namaAlgoritma, biaya, expanded_nodes, waktuEksekusi = data
    print(
        f"{namaAlgoritma:<31}"
        f" | Cost = {biaya:<5}"
        f" | Expanded = {expanded_nodes:<3}"
        f" | Time = {waktuEksekusi:.4f} ms"
    )
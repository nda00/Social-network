# ----------------------------
# Basit Graph sınıfı
from graph import Graph
from algorithms.dijkstra import dijkstra
from algorithms.centrality import degree_centrality
from algorithms.welsh_powell import welsh_powell
from visualization import draw_graph
from data_io import kaydet_json, yukle_json

class Graph:
    # 1️⃣ Grafı oluştur
g = Graph()

# 2️⃣ Dinamik ağırlığı hesapla ve kenarı ekle
ağırlık = g.hesapla_agirlik("A", "B")  # "A" ile "B" arasındaki maliyeti hesapla
g.add_edge("A", "B", ağırlık)          # Kenarı grafın içine ekle

# 3️⃣ Başka kenarlar da ekle
ağırlık = g.hesapla_agirlik("A", "C")
g.add_edge("A", "C", ağırlık)

ağırlık = g.hesapla_agirlik("B", "C")
g.add_edge("B", "C", ağırlık)
def __init__(self):
        self.nodes = []
        self.adj = {}

def add_node(self, node):
        if node not in self.nodes:
            self.nodes.append(node)
            self.adj[node] = []

def add_edge(self, from_node, to_node, weight):
        if from_node not in self.nodes:
            self.add_node(from_node)
        if to_node not in self.nodes:
            self.add_node(to_node)
        self.adj[from_node].append((to_node, weight))
        self.adj[to_node].append((from_node, weight))  # yönsüz graph

# ----------------------------
# Dijkstra algoritması
def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph.nodes}
    distances[start] = 0
    visited = []

    while len(visited) < len(graph.nodes):
        min_node = None
        for node in graph.nodes:
            if node not in visited:
                if min_node is None or distances[node] < distances[min_node]:
                    min_node = node

        for neighbor, weight in graph.adj[min_node]:
            new_distance = distances[min_node] + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

        visited.append(min_node)

    return distances

# ----------------------------
# Degree centrality
def degree_centrality(graph):
    result = {}
    for node in graph.nodes:
        result[node] = len(graph.adj[node])
    return result

# Buraya yapıştır -> Welsh–Powell fonksiyonu
def welsh_powell(graph):
    # 1. Düğümleri komşu sayısına göre sırala (en çok komşusu olan önce)
    nodes_sorted = sorted(graph.nodes, key=lambda n: len(graph.adj[n]), reverse=True)

    color_assignment = {}  # Düğüm: renk ataması için sözlük
    color = 0  # İlk renk numarası

    # 2. Tüm düğümleri sırayla gez
    for node in nodes_sorted:
        if node not in color_assignment:
            # a) Bu düğüme yeni renk ver
            color_assignment[node] = color

            # b) Aynı rengi diğer düğümlere uygula, ama komşulara değil
            for other_node in nodes_sorted:
                if other_node not in color_assignment:  # Henüz boyanmamışsa
                    can_use_color = True
                    # Komşuları kontrol et
                    for neighbor, _ in graph.adj[other_node]:
                        if color_assignment.get(neighbor) == color:
                            can_use_color = False
                            break
                    if can_use_color:
                        color_assignment[other_node] = color  # Rengi uygula

            # c) Sonraki renk numarasına geç
            color += 1

    return color_assignment  # Düğüm: renk sözlüğünü döndür
# ----------------------------
# Programın çalıştığı bölüm
if __name__ == "__main__":
    g = Graph()
    g.add_edge("A","B")
    g.add_edge("A","C")
    g.add_edge("B","C")
    g.add_edge("B","D")
    g.add_edge("C","D")

    # Algoritmaları çalıştır ve terminalde sonucu gör
print("Dijkstra A'dan:", dijkstra(g,"A"))
print("Degree centrality:", degree_centrality(g))

colors = welsh_powell(g)
print("Welsh–Powell renk ataması:", colors)

# Grafı ekranda göster
draw_graph(g, colors)

kaydet_json(g, "grafim.json")

g2 = Graph()
yukle_json(g2, "grafim.json")  # JSON dosyasından yükleme yapıldı

print("Dijkstra A'dan:", dijkstra(g,"A"))
print("Degree centrality:", degree_centrality(g))
print("Dijkstra A'dan:", dijkstra(g2, "A"))
print("Degree centrality:", degree_centrality(g2))

colors = welsh_powell(g2)
print("Welsh–Powell renk ataması:", colors)

draw_graph(g2, colors)
colors = welsh_powell(g)
print("Welsh–Powell renk ataması:", colors)

draw_graph(g, colors)  # <-- Grafı ekranda gösterir
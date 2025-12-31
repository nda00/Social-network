"""import networkx as nx
import matplotlib.pyplot as plt

def draw_graph(graph, colors=None):
    # NetworkX grafını oluştur
    G = nx.Graph()
    for node_id in graph.nodes:
        G.add_node(node_id)
    for edge in graph.edges:
        G.add_edge(edge.node1, edge.node2, weight=edge.weight)

    # Düğüm pozisyonları
    pos = nx.spring_layout(G)

    # Düğümlerin renkleri
    if colors:
        node_colors = [colors[n] for n in G.nodes()]
    else:
        node_colors = 'lightblue'

    # Graf çizimi
    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=800)

    # Kenar ağırlıklarını yazdır
    labels = {(e.node1, e.node2): e.weight for e in graph.edges}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # Grafı ekranda göster
    plt.show()"""
import networkx as nx       # Graf çizmek için kütüphane
import matplotlib.pyplot as plt  # Grafiği ekranda göstermek için

def draw_graph(graph, colors=None):
    # 1️⃣ Grafı oluştur
    G = nx.Graph()  # NetworkX grafı
    for node_id in graph.nodes:   # Her düğümü ekle
        G.add_node(node_id)
    for edge in graph.edges:      # Her kenarı ekle
        G.add_edge(edge.node1, edge.node2, weight=edge.weight)

    # 2️⃣ Düğümlerin konumlarını ayarla (ekranda düzgün görünmeleri için)
    pos = nx.spring_layout(G)

    # 3️⃣ Renkleri hazırla
    if colors:   # Eğer Welsh–Powell renkleri verilmişse kullan
        node_colors = [colors[n] for n in G.nodes()]
    else:        # Yoksa tüm düğümler mavi olsun
        node_colors = 'lightblue'

    # 4️⃣ Grafı çiz
    fig, ax = plt.subplots()  # Grafı çizmek için pencere oluştur
    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=800, ax=ax)  # Düğümleri çiz

    # Kenar ağırlıklarını ekranda göster
    labels = {(e.node1, e.node2): e.weight for e in graph.edges}  # Her kenarın ağırlığı
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, ax=ax)

    # 5️⃣ Tıklama olayını ekle
    def tikla(event):
        x, y = event.xdata, event.ydata   # Tıklanan noktanın koordinatları
        if x is None or y is None:        # Eğer fare graf dışında tıklanırsa geç
            return
        for node, (nx_pos, ny_pos) in pos.items():  # Tüm düğümleri gez
            # Fareyi düğüme yaklaştır
            if (nx_pos - x)**2 + (ny_pos - y)**2 < 0.05:
                n = graph.nodes[node]  # Tıklanan düğümün bilgisi
                # Bilgileri ekrana yazdır
                print("---- Düğüm Bilgisi ----")
                print("Düğüm:", node)
                print("Aktiflik:", n.aktiflik)
                print("Etkileşim:", n.etkilesim)
                print("Komşular:", n.komsular)
                break

    # 6️⃣ Tıklamayı graf penceresine bağla
    fig.canvas.mpl_connect('button_press_event', tikla)

    # 7️⃣ Grafı ekranda göster
    plt.show()
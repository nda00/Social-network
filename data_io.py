"""import json  # JSON dosyalarıyla çalışmak için hazır kütüphane

# ==========================
# 1️⃣ Grafı kaydetme fonksiyonu
# ==========================
def kaydet_json(graph, dosya_adi):
    # Kaydetmek için kutu oluşturuyoruz
    data = {
        "nodes": {},  # Düğümler için boş kutu
        "edges": []   # Kenarlar için boş liste
    }

    # 1. Düğümleri kaydet
    for node_id, node in graph.nodes.items():  # Tüm düğümleri gez
        data["nodes"][node_id] = {
            "aktiflik": node.aktiflik,      # Düğümün aktiflik değeri
            "etkilesim": node.etkilesim,    # Düğümün etkileşim değeri
            "komsular": node.komsular       # Düğümün komşuları
        }

    # 2. Kenarları kaydet
    for edge in graph.edges:  # Tüm kenarları gez
        data["edges"].append({
            "node1": edge.node1,  # Kenarın başladığı düğüm
            "node2": edge.node2,  # Kenarın bittiği düğüm
            "weight": edge.weight # Kenarın ağırlığı
        })

    # 3. Dosyaya yaz
    with open(dosya_adi, "w") as f:  # Dosyayı aç veya oluştur
        json.dump(data, f, indent=4)  # Verileri yaz
    print(f"Graf {dosya_adi} olarak kaydedildi!")  # Bilgi mesajı

# ==========================
# 2️⃣ Grafı JSON’dan yükleme
# ==========================
def yukle_json(graph, dosya_adi):
    with open(dosya_adi, "r") as f:  # Dosyayı aç
        data = json.load(f)           # İçindeki bilgileri oku

    # 1. Düğümleri temizle ve ekle
    graph.nodes = {}  # Önce eski düğümleri sil
    for node_id, n in data["nodes"].items():  # Tüm düğümleri ekle
        graph.add_node(node_id, n["aktiflik"], n["etkilesim"])
        graph.nodes[node_id].komsular = n["komsular"]

    # 2. Kenarları temizle ve ekle
    graph.edges = []  # Önce eski kenarları sil
    for e in data["edges"]:  # Tüm kenarları ekle
        graph.add_edge(e["node1"], e["node2"], e["weight"])

    print(f"Graf {dosya_adi} dosyasından yüklendi!")  # Bilgi mesajı
    # JSON kaydetme
def kaydet_json(...):
    ...

# JSON yükleme
def yukle_json(...):
    ...

# --- CSV kodlarını buraya ekle ---
import csv  # CSV için gerekli

def kaydet_csv(graph, dosya_adi):
    ...

def yukle_csv(graph, dosya_adi):
    ..."""
import json  # JSON ile dosya okuma/yazma yapmak için gerekli kütüphane

# 1️⃣ Grafı kaydetmek için basit bir fonksiyon
def kaydet_json(graph, dosya_adi):
    # Grafın içindeki düğümler ve kenarları bir sözlüğe çeviriyoruz
    veri = {
        "nodes": list(graph.nodes),  # Tüm düğümler
        "edges": []                  # Kenarları boş listeye ekleyeceğiz
    }

    # Kenarları listeye ekle
    for kenar in graph.edges:
        veri["edges"].append({
            "node1": kenar.node1,       # Kenarın başladığı düğüm
            "node2": kenar.node2,       # Kenarın bittiği düğüm
            "weight": kenar.weight      # Kenarın ağırlığı (mesafe vb.)
        })

    # JSON dosyasına yaz
    with open(dosya_adi, "w") as f:
        json.dump(veri, f)  # Sözlüğü dosyaya kaydet

    print(f"{dosya_adi} kaydedildi.")  # Bilgi mesajı

# 2️⃣ JSON dosyasından grafı tekrar yüklemek için basit fonksiyon
def yukle_json(dosya_adi):
    # Dosyayı aç ve içindeki veriyi oku
    with open(dosya_adi, "r") as f:
        veri = json.load(f)

    # Yeni boş bir graf oluştur
    g = Graph()

    # Kenarları ekle
    for kenar in veri["edges"]:
        # Eğer ağırlık yoksa 1 kullan
        g.add_edge(kenar["node1"], kenar["node2"], kenar.get("weight", 1))

    return g  # Oluşturulan grafı geri döndür
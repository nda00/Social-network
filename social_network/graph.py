# Graph sınıfı: Sosyal ağı temsil ederclass Graph:
class Graph: 
    # Dinamik ağırlık hesaplama
def hesapla_agirlik(self, node1, node2):
    """
    İki düğüm arasındaki ağırlığı hesaplar.
    Basit örnek: düğümler farklıysa 2, aynıysa 1
    Gerçek projede buraya Aktiflik, Etkileşim, Bağlantı sayısı gibi hesaplamalar yazılır.
    """
    if node1 == node2:
        return 1
    else:
        return 2
    def __init__(self):
        # Sistemdeki tüm düğümleri tutar (kullanıcılar)
        self.nodes = {}

        # Komşuluk listesi
        # Örnek: {1: [(2, 1), (3, 1)]}
        self.adj = {}

    def add_node(self, node_id):
        # Eğer bu düğüm daha önce eklenmediyse
        if node_id not in self.nodes:
            # Düğümü ekle
            self.nodes[node_id] = node_id

            # Bu düğüm için boş komşu listesi oluştur
            self.adj[node_id] = []

    def add_edge(self, a, b, weight=1):
        # Kendi kendine bağlantıyı engelle
        if a == b:
            return

        # a ile b arasında bağlantı kur (yönsüz)
        self.adj[a].append((b, weight))
        self.adj[b].append((a, weight))
# Dinamik ağırlık hesaplama
    def hesapla_agirlik(self, node1, node2):
    """
    """İki düğüm arasındaki ağırlığı hesaplar.""""""
    Örnek: düğümlerin özellikleri farkına göre ağırlık veriyoruz.
    """
    # Basit örnek: eğer düğüm isimleri aynıysa 1, farklıysa 2
    # Gerçek projede burada özellikler (Aktiflik, Etkileşim vb.) kullanılacak"""
    if node1 == node2:
        return 1
    else:
        return 2        

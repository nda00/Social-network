# Bu sınıf sosyal ağdaki bir kullanıcıyı (düğümü) temsil eder

class Node:
    def __init__(self, node_id, aktiflik, etkilesim, baglanti):
        self.id = node_id
        self.aktiflik = aktiflik
        self.etkilesim = etkilesim
        self.baglanti = baglanti

    def __repr__(self):
        return f"Node({self.id})"
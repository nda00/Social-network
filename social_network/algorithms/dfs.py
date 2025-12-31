# DFS algoritması
# Bir düğümden başlayarak derinlemesine gezme yapar
def dfs(graph, start, visited=None):
    # İlk çağrıda visited listesi yoksa oluştur
    if visited is None:
        visited = []

    # Mevcut düğümü ziyaret edildi olarak işaretle
    visited.append(start)

    # Mevcut düğümün komşularını gez
    for neighbor, _ in graph.adj[start]:
        # Eğer komşu ziyaret edilmediyse
        if neighbor not in visited:
            # DFS fonksiyonunu tekrar çağır (derine git)
            dfs(graph, neighbor, visited)

    # Ziyaret edilen düğümleri geri döndür
    return visited
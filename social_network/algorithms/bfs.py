# BFS algoritması
# Başlangıç düğümünden erişilebilen tüm düğümleri bulur
def bfs(graph, start):
    # Ziyaret edilen düğümler
    visited = []

    # BFS için kuyruk yapısı
    queue = []

    # Başlangıç düğümünü kuyruğa ekle
    queue.append(start)
    visited.append(start)

    # Kuyruk boş olmadığı sürece devam et
    while queue:
        # Kuyruğun başındaki elemanı al
        current = queue.pop(0)

        # Mevcut düğümün komşularını gez
        for neighbor, _ in graph.adj[current]:
            # Eğer bu komşu daha önce ziyaret edilmediyse
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    # Ziyaret edilen düğümleri geri döndür
    return visited
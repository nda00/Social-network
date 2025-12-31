def astar(graph, start, goal):
    # Ziyaret edilen (gidilmiş) düğümleri tutacağımız liste
    visited = []

    # Gidilecek düğümler kuyruğu
    # Her eleman: (şu anki düğüm, o ana kadar gidilen yol)
    queue = [(start, [start])]

    # Kuyruk boş olmadığı sürece devam et
    while queue:
        # Kuyruğun başındaki elemanı al
        # current = şu an bulunduğumuz düğüm
        # path = buraya gelene kadar izlenen yol
        current, path = queue.pop(0)

        # Eğer şu anki düğüm hedef düğümse
        # yolu bulduk demektir, yolu geri döndür
        if current == goal:
            return path

        # Bu düğümü ziyaret edilmiş olarak işaretle
        visited.append(current)

        # Şu anki düğümün tüm komşularına bak
        for neighbor, _ in graph.adj[current]:
            # Eğer bu komşuya daha önce gitmediysek
            if neighbor not in visited:
                # Komşuyu kuyruğa ekle
                # path + [neighbor] → yolu bir adım uzat
                queue.append((neighbor, path + [neighbor]))

    # Eğer hedefe hiç ulaşılamadıysa
    return None
# En çok arkadaşı olan düğümü bulur (sözlük tabanlı graf için)
def degree_centrality(graph):
    result = {}
    for node in graph:
        result[node] = len(graph[node])  # Komşu sayısı
    return result
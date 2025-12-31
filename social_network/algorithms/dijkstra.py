def dijkstra(graph, start):
    # Başlangıçta tüm düğümlere sonsuz mesafe
    distances = {node: float('inf') for node in graph.nodes}
    distances[start] = 0

    visited = []

    while len(visited) < len(graph.nodes):
        # Henüz ziyaret edilmemiş en kısa mesafeli düğümü bul
        min_node = None
        for node in graph.nodes:
            if node not in visited:
                if min_node is None or distances[node] < distances[min_node]:
                    min_node = node

        # Komşuların mesafesini güncelle
        for neighbor, weight in graph.adj[min_node]:
            new_distance = distances[min_node] + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

        visited.append(min_node)

    return distances
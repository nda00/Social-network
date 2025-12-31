def welsh_powell(graph):
    # Her düğümün hangi renkte olduğunu tutacağız
    # Örnek: {1: 0, 2: 1, 3: 0}
    result = {}

    # İlk kullanılacak renk numarası
    color = 0

    # Düğümleri, komşu sayısına göre büyükten küçüğe sırala
    # Çok bağlantısı olan düğümler önce boyanır
    nodes = sorted(
        graph.nodes,                     # Tüm düğümler
        key=lambda x: len(graph.adj[x]), # Düğümün komşu sayısı
        reverse=True                     # Büyükten küçüğe sırala
    )

    # Sırayla her düğümü dolaş
    for node in nodes:

        # Eğer bu düğüm daha önce boyanmadıysa
        if node not in result:

            # Bu düğüme mevcut rengi ata
            result[node] = color

            # Diğer düğümlere bak
            for other in nodes:

                # Eğer diğer düğüm henüz boyanmadıysa
                if other not in result:

                    # other düğümü, node düğümünün komşusu DEĞİLSE
                    # (yani aralarında kenar yoksa)
                    if all(other != n for n, _ in graph.adj[node]):
                        
                        # Aynı rengi verebiliriz
                        result[other] = color

            # Bir sonraki renk numarasına geç
            color += 1

    # Sonuç olarak her düğümün rengini döndür
    return result
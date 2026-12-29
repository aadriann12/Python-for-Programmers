def frecuente(eventos):
    from collections import Counter

    pares = Counter(eventos).most_common(1)
    return pares[0][0] if pares else None

def ranking(pares):
    return sorted(pares, key=lambda p: (-p[1], p[0]))

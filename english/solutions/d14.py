def ranking(pairs):
    return sorted(pairs, key=lambda p: (-p[1], p[0]))

def anotar(x, *, historial=None):
    if historial is None:
        historial = []
    historial.append(x)
    return historial

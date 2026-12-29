def record(x, *, history=None):
    if history is None:
        history = []
    history.append(x)
    return history

def missing(required, current):
    return sorted(set(required) - set(current))

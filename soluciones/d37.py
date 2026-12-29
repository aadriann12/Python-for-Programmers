def seguro(fn):
    from functools import wraps

    @wraps(fn)
    def ejecutar(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except ValueError:
            return None

    return ejecutar

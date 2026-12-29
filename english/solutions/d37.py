def safe(fn):
    from functools import wraps

    @wraps(fn)
    def call(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except ValueError:
            return None

    return call

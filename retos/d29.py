"""Devuelve una pareja de estado y diccionario. GET /status responde 200 y {"ok": True}. Para ruta desconocida usa 404 y para método incorrecto usa 405, ambos con diccionario vacío."""


def route(method, path):
    raise NotImplementedError

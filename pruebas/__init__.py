"""El evaluador elige qué implementación usar antes de importar las pruebas."""

from importlib import import_module

carpeta = "retos"


def cargar(dia, nombre):
    return getattr(import_module(f"{carpeta}.d{dia:02}"), nombre)

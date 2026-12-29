class Lote:
    def __init__(self, datos):
        self.datos = tuple(datos)

    def __iter__(self):
        return iter(self.datos)

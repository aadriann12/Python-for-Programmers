from dataclasses import dataclass


@dataclass(frozen=True)
class Pedido:
    precio: int
    unidades: int

    @property
    def total(self):
        return self.precio * self.unidades

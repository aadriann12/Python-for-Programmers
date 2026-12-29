from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    price: int
    units: int

    @property
    def total(self):
        return self.price * self.units

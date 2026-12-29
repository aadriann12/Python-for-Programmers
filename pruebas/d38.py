import asyncio
import unittest

from pruebas import cargar


async def buscar(i):
    return i * 2


async def paralelo(funcion):
    pendientes = 3
    listos = asyncio.Event()

    async def esperar(i):
        nonlocal pendientes
        pendientes -= 1
        if not pendientes:
            listos.set()
        await listos.wait()
        return i * 2

    return await asyncio.wait_for(funcion([3, 1, 3], esperar), timeout=2)


consultar = cargar(38, "consultar")


class Dia38(unittest.TestCase):
    def test_sin_consultas(self):
        self.assertEqual(asyncio.run(consultar([], buscar)), [])

    def test_solapamiento(self):
        self.assertEqual(asyncio.run(paralelo(consultar)), [6, 2, 6])

    def test_orden_de_entrada(self):
        self.assertEqual(asyncio.run(consultar([5, 2], buscar)), [10, 4])

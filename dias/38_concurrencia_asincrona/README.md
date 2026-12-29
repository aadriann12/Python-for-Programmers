[37 · Funciones y decoradores](../37_funciones_y_decoradores/README.md) · [Temario](../../README.md#temario)

# 38 · Concurrencia asíncrona

**¿Cómo solapar esperas y conservar el orden de entrada?**

Una corrutina cede el control al suspenderse en un `await`. Si esperas cada consulta dentro de un bucle, cada una empieza después de terminar la anterior. Al entregar varias corrutinas a `asyncio.gather` se pueden solapar sus esperas. Para una aplicación grande limita el número de peticiones simultáneas.

## Predice la salida

En Python llamar a `asyncio.sleep` crea una corrutina. `asyncio.run` gestiona el bucle y devuelve el resultado. Observa qué ocurre cuando la espera es cero.

```python
import asyncio

print(asyncio.run(asyncio.sleep(0, result=42)))
```

<details>
<summary>Comprobar predicción</summary>

```text
42
```

</details>

## Ejemplo paso a paso

```python
import asyncio


async def consulta(nombre, demora):
    await asyncio.sleep(demora)
    return nombre.upper()


async def main():
    respuestas = await asyncio.gather(consulta("a", 0.01), consulta("b", 0))
    print(respuestas)


asyncio.run(main())
```

El programa imprime

```text
['A', 'B']
```

Aunque la consulta B puede acabar antes, el resultado ocupa la segunda posición. En una terminal usa `asyncio.run` para iniciar el bucle. Dentro de otra corrutina o de un cuaderno que ya tenga un bucle activo usa `await`. Una operación de CPU larga bloquearía otras tareas del mismo hilo.

## Reto del día

Escribe una función async que ejecute buscar(id) de forma concurrente para cada id y devuelva una lista en orden, incluidos duplicados.

Abre [retos/d38.py](../../retos/d38.py) y completa esta definición.

```python
async def consultar(ids, buscar): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d38 import consultar

import asyncio


async def buscar(i):
    return i * 2


print(asyncio.run(consultar([3, 1, 3], buscar)))
```

```text
[6, 2, 6]
```

<details>
<summary>Necesito una pista</summary>

Genera una corrutina por identificador y expande el iterable con `*` al pasarlo a `gather`. Conserva los duplicados. Las pruebas esperan que las tres búsquedas hayan empezado antes de dejar terminar a ninguna.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 38
```

[Leer los casos de prueba](../../pruebas/d38.py) · [Comparar con la solución](../../soluciones/d38.py)

## Repaso sin mirar el código

¿Qué pasa por defecto si una corrutina de `gather` falla?

<details>
<summary>Ver respuesta</summary>

La primera excepción se propaga a quien espera. El propio gather no cancela automáticamente las demás por ese fallo. Para cancelación coordinada estudia `TaskGroup`.

</details>

**Para ir más lejos.** Limita la concurrencia con `asyncio.Semaphore(2)` y mide el máximo de consultas activas sin depender del tiempo de pared.

[Documentación de Python](https://docs.python.org/es/3/library/asyncio-task.html#running-tasks-concurrently)

---

[37 · Funciones y decoradores](../37_funciones_y_decoradores/README.md) · [Temario](../../README.md#temario)

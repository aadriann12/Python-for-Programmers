[12 · Módulos](../12_modulos/README.md) · [Temario](../../README.md#temario) · [14 · Funciones de orden superior](../14_funciones_de_orden_superior/README.md)

# 13 · Comprensión de listas

**Transformación, filtrado y expresiones**

Lee `[x*x for x in range(6) if x % 2]` empezando por el recorrido. Pasan 1, 3 y 5, y el resultado contiene 1, 9 y 25. Si quieres elegir entre dos resultados por elemento, escribe la condición antes del for.

## Práctica · Comprensiones

**¿Cómo traducir una cadena de filtros y transformaciones?**

Empieza por un bucle que construya una lista. Localiza el iterable, la condición que permite pasar y el valor que añadirías con `append`. En una comprensión se escribe primero ese último valor. La ejecución sigue empezando por la iteración y solo evalúa el valor para las filas admitidas.

## Predice la salida

Si vienes de LINQ, identifica el equivalente de `Where` y `Select`. Recuerda que `range(5)` empieza en cero y termina antes de cinco.

```python
print([n * 2 for n in range(5) if n % 2])
```

<details>
<summary>Comprobar predicción</summary>

```text
[2, 6]
```

</details>

## Ejemplo paso a paso

```python
filas = [{"precio": 3}, {}, {"precio": 0}]
precios = []
for fila in filas:
    if "precio" in fila:
        precios.append(fila["precio"] * 100)
compacta = [f["precio"] * 100 for f in filas if "precio" in f]
print(precios, compacta)
```

El programa imprime

```text
[300, 0] [300, 0]
```

La condición conserva el precio cero porque comprueba la presencia de la clave. En el reto se filtra por el valor de una marca booleana. Si la lógica requiere varios caminos, nombres intermedios o manejo de errores, conserva un bucle explícito.

## Reto del día

Extrae los nombres en minúsculas de los usuarios con activo verdadero. Omite registros sin esa marca.

Abre [retos/d13.py](../../retos/d13.py) y completa esta definición.

```python
def activos(usuarios): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d13 import activos

print(activos([{"nombre": "ANA", "activo": True}, {"nombre": "Sol"}]))
```

```text
['ana']
```

<details>
<summary>Necesito una pista</summary>

En los registros activos siempre hay `"nombre"`. Consulta `"activo"` con `get` y llama a `lower()` solo después de filtrar.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 13
```

[Leer los casos de prueba](../../pruebas/d13.py) · [Comparar con la solución](../../soluciones/d13.py)

## Repaso sin mirar el código

¿Qué diferencia hay entre el `if` final y un `if ... else` al principio?

<details>
<summary>Ver respuesta</summary>

El final decide si se incluye el elemento. La expresión condicional inicial elige qué valor producir para cada elemento que entra.

</details>

**Para ir más lejos.** Genera un diccionario de identificadores a nombres normalizados. Decide qué hacer si hay identificadores repetidos.

[Documentación de Python](https://docs.python.org/es/3/tutorial/datastructures.html#list-comprehensions)

---

[12 · Módulos](../12_modulos/README.md) · [Temario](../../README.md#temario) · [14 · Funciones de orden superior](../14_funciones_de_orden_superior/README.md)

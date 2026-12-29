[04 · Cadenas de texto](../04_cadenas_de_texto/README.md) · [Temario](../../README.md#temario) · [06 · Tuplas](../06_tuplas/README.md)

# 05 · Listas

**Índices, mutación y copias**

Una lista conserva el orden y admite duplicados. `xs.append(x)` añade un elemento y `xs.extend(ys)` recorre otra colección. Ambos modifican la lista y devuelven None. Compara `xs.copy()` con `ys = xs`.

## Práctica · Listas compartidas

**¿Cómo construir una cuadrícula con filas independientes?**

Un tablero necesita una lista por fila. Si construyes una fila y la repites, cada casilla de la lista exterior apunta al mismo objeto. En una comprensión, la expresión de la izquierda se evalúa una vez por vuelta. El nombre `_` indica que no necesitas usar el contador.

## Predice la salida

Al asignar arrays en Swift tienes semántica de valor. En Python, fíjate en cuántas veces se crea la lista interior.

```python
m = [[]] * 2
m[0].append(1)
print(m)
```

<details>
<summary>Comprobar predicción</summary>

```text
[[1], [1]]
```

</details>

## Ejemplo paso a paso

```python
mal = [[0] * 2] * 3
bien = [[0] * 2 for _ in range(3)]
mal[0][1] = 9
bien[0][1] = 9
print(mal)
print(bien)
```

El programa imprime

```text
[[0, 9], [0, 9], [0, 9]]
[[0, 9], [0, 0], [0, 0]]
```

Repetir el entero cero dentro de una fila funciona porque un entero es inmutable. La asignación sustituye una posición de la fila. Repetir la fila completa comparte el objeto sobre el que se hace esa sustitución.

## Reto del día

Crea n listas vacías independientes. Prueba a modificar solo la primera.

Abre [retos/d05.py](../../retos/d05.py) y completa esta definición.

```python
def filas(n): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d05 import filas

print(filas(3))
```

```text
[[], [], []]
```

<details>
<summary>Necesito una pista</summary>

Escribe la lista vacía dentro de la expresión que se evalúa en cada vuelta de `range(n)`.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 5
```

[Leer los casos de prueba](../../pruebas/d05.py) · [Comparar con la solución](../../soluciones/d05.py)

## Repaso sin mirar el código

¿Basta con aplicar `mal.copy()` al tablero?

<details>
<summary>Ver respuesta</summary>

Solo se duplica la lista exterior. Las referencias interiores permanecen compartidas.

</details>

**Para ir más lejos.** Construye una matriz de 3 × 3, modifica la diagonal y verifica que quedan exactamente seis ceros.

[Documentación de Python](https://docs.python.org/es/3/tutorial/datastructures.html#list-comprehensions)

---

[04 · Cadenas de texto](../04_cadenas_de_texto/README.md) · [Temario](../../README.md#temario) · [06 · Tuplas](../06_tuplas/README.md)

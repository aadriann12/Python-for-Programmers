[05 · Listas](../05_listas/README.md) · [Temario](../../README.md#temario) · [07 · Conjuntos](../07_conjuntos/README.md)

# 06 · Tuplas

**Inmutabilidad, empaquetado y desempaquetado**

La pareja `p = (3, 5)` fija dos posiciones. Puedes leer `p[0]` y asignar `x, y = p`. Una tupla sirve de clave si todos sus elementos son hashables. Una lista interna sigue siendo mutable.

## Práctica · Desempaquetado

**¿Cómo separar campos de longitud variable?**

Una línea de registro puede empezar por la hora, incluir varias palabras y acabar con un código. En el lado izquierdo de la asignación reserva un nombre para cada extremo y recoge los campos libres con una estrella. Solo puede haber una captura con estrella en ese nivel.

## Predice la salida

Como en la desestructuración de JavaScript, separa mentalmente los valores fijos y los que irán a la captura. ¿Qué tipo tendrá el centro?

```python
a, *centro, b = range(5)
print(a, centro, b)
```

<details>
<summary>Comprobar predicción</summary>

```text
0 [1, 2, 3] 4
```

</details>

## Ejemplo paso a paso

```python
for linea in ("10:05 alta usuario 201", "10:06 204"):
    hora, *mensaje, estado = linea.split()
    print(hora, mensaje, estado)
```

El programa imprime

```text
10:05 ['alta', 'usuario'] 201
10:06 [] 204
```

El segundo mensaje es una lista vacía. Con un solo campo faltaría uno de los valores obligatorios y Python lanzaría `ValueError`. La captura consume el iterable y guarda toda la parte intermedia en memoria.

## Reto del día

Separa una secuencia no vacía en (lista de directorios, nombre final).

Abre [retos/d06.py](../../retos/d06.py) y completa esta definición.

```python
def ruta(partes): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d06 import ruta

print(ruta(["src", "app", "main.py"]))
```

```text
(['src', 'app'], 'main.py')
```

<details>
<summary>Necesito una pista</summary>

Para rutas solo necesitas fijar el último elemento. Pon la captura delante del nombre de archivo.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 6
```

[Leer los casos de prueba](../../pruebas/d06.py) · [Comparar con la solución](../../soluciones/d06.py)

## Repaso sin mirar el código

¿Qué tipo tiene `(42)` y cómo escribirías una tupla de un elemento?

<details>
<summary>Ver respuesta</summary>

`(42)` sigue siendo un entero. La tupla se escribe `(42,)`. Esta coma será importante al pasar parámetros a SQLite.

</details>

**Para ir más lejos.** Separa el primer y último salto de una ruta de red. Decide qué hacer si solo hay un salto.

[Documentación de Python](https://docs.python.org/es/3/tutorial/datastructures.html#tuples-and-sequences)

---

[05 · Listas](../05_listas/README.md) · [Temario](../../README.md#temario) · [07 · Conjuntos](../07_conjuntos/README.md)

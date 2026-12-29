[13 · Comprensión de listas](../13_comprension_de_listas/README.md) · [Temario](../../README.md#temario) · [15 · Errores de tipo](../15_errores_de_tipo/README.md)

# 14 · Funciones de orden superior

**Callbacks, lambda, map, filter y sorted**

Una función de orden superior recibe o devuelve funciones. `list(map(str, [1, 2]))` aplica la conversión a cada entero. `filter` conserva los elementos que pasan una prueba y `sorted` acepta una función que calcula la clave.

## Práctica · Ordenación estable

**¿Cómo ordenar una clasificación que mezcla dos sentidos?**

El criterio de ordenación puede devolver una tupla. Python compara primero su campo inicial, recurre al siguiente en caso de empate y mantiene el orden de entrada si toda la clave coincide. Convierte solo la prioridad numérica en su opuesto si quieres que los números grandes aparezcan antes.

## Predice la salida

En una cadena de métodos de Ruby podrías usar `sort_by`. Aquí la clave es la longitud. ¿Cuál de los dos textos cortos irá primero?

```python
print(sorted(["zz", "a", "b"], key=len))
```

<details>
<summary>Comprobar predicción</summary>

```text
['a', 'b', 'zz']
```

</details>

## Ejemplo paso a paso

```python
tareas = [("web", 2), ("api", 2), ("db", 4)]


def clave(tarea):
    nombre, prioridad = tarea
    return -prioridad, nombre


print([clave(t) for t in tareas])
print(sorted(tareas, key=clave))
print(tareas)
```

El programa imprime

```text
[(-2, 'web'), (-2, 'api'), (-4, 'db')]
[('db', 4), ('api', 2), ('web', 2)]
[('web', 2), ('api', 2), ('db', 4)]
```

Las claves intermedias explican el resultado. `-4` aparece antes que `-2` y dentro de la misma prioridad se compara el nombre. Con `reverse=True` aplicado a una tupla de campos positivos invertirías también el criterio alfabético.

## Reto del día

Ordena pares (nombre, puntos) por puntos descendentes y nombre ascendente sin alterar la entrada.

Abre [retos/d14.py](../../retos/d14.py) y completa esta definición.

```python
def ranking(pares): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d14 import ranking

print(ranking([("Sol", 8), ("Eva", 8), ("Ada", 9)]))
```

```text
[('Ada', 9), ('Eva', 8), ('Sol', 8)]
```

<details>
<summary>Necesito una pista</summary>

Pasa la función como `key=clave`, sin llamarla. Una `lambda` corta también sirve.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 14
```

[Leer los casos de prueba](../../pruebas/d14.py) · [Comparar con la solución](../../soluciones/d14.py)

## Repaso sin mirar el código

¿Cuándo notarías que una ordenación es estable?

<details>
<summary>Ver respuesta</summary>

Si dos registros tienen la misma clave de ordenación y difieren en otro campo, podrás comprobar que conservan el orden en que llegaron.

</details>

**Para ir más lejos.** Ordena sin distinguir mayúsculas con `casefold()`. Comprueba qué sucede con dos nombres cuya clave coincide.

[Documentación de Python](https://docs.python.org/es/3/howto/sorting.html#sort-stability-and-complex-sorts)


**Ampliación** · [37 · Funciones y decoradores](../37_funciones_y_decoradores/README.md)

---

[13 · Comprensión de listas](../13_comprension_de_listas/README.md) · [Temario](../../README.md#temario) · [15 · Errores de tipo](../15_errores_de_tipo/README.md)

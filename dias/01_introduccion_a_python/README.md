[Temario](../../README.md#temario) · [02 · Variables y funciones integradas](../02_variables_y_funciones_integradas/README.md)

# 01 · Introducción a Python

**Intérprete, scripts, nombres e identidad**

Ejecuta `python3 --version` y abre `python3` para probar expresiones. En un archivo .py la sangría delimita los bloques y `print` muestra resultados. Prueba `a = b = []` y observa qué comparten los dos nombres. [Prepara tu entorno](../../guias/empezar.md).

## Práctica · Valores e identidad

**¿Por qué cambia mi copia?**

Piensa en una cesta de compra. Al escribir `otra = cesta` enlazas un segundo nombre con la misma lista. Si añades un artículo por cualquiera de los dos nombres, los dos lo ven. Si reasignas `otra = []`, solo mueves ese nombre. Esta diferencia entre modificar y reasignar también explica qué cambios sobreviven a una llamada a una función.

## Predice la salida

En Java los objetos se comparan por referencia con `==`. En JavaScript dos arrays distintos no son idénticos con `===`. En Python `==` delega la comparación en el tipo y `is` comprueba identidad.

```python
a = [1]
b = [1]
print(a == b, a is b)
```

<details>
<summary>Comprobar predicción</summary>

```text
True False
```

</details>

## Ejemplo paso a paso

```python
cesta = ["pan"]
otra = cesta
copia = cesta.copy()
otra.append("té")
print(cesta, copia)
print(otra is cesta, copia is cesta)
```

El programa imprime

```text
['pan', 'té'] ['pan']
True False
```

`copy()` crea una lista exterior nueva. Si hubiese otra lista dentro, ambas copias seguirían compartiendo esa lista interior. Con enteros o cadenas, las optimizaciones del intérprete hacen que `is` sea una prueba poco fiable del contenido.

## Reto del día

Devuelve una tupla de dos booleanos con la igualdad y la identidad.

Abre [retos/d01.py](../../retos/d01.py) y completa esta definición.

```python
def comparar(a, b): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d01 import comparar

print(comparar([1], [1]))
```

```text
(True, False)
```

<details>
<summary>Necesito una pista</summary>

En un `return`, dos expresiones separadas por coma forman una tupla. Calcula cada respuesta por separado.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 1
```

[Leer los casos de prueba](../../pruebas/d01.py) · [Comparar con la solución](../../soluciones/d01.py)

## Repaso sin mirar el código

¿Puede una lista ser igual a otra y tener identidad distinta?

<details>
<summary>Ver respuesta</summary>

Sí. Dos listas recién creadas con los mismos valores pasan `==`. Para descubrir si comparten el contenedor puedes usar `is` o modificar una y observar la otra.

</details>

**Para ir más lejos.** Repite la copia con `[["pan"]]`. Añade té a la lista interior y explica qué necesitarías copiar para aislarla.

[Documentación de Python](https://docs.python.org/es/3/reference/expressions.html#is-not)

---

[Temario](../../README.md#temario) · [02 · Variables y funciones integradas](../02_variables_y_funciones_integradas/README.md)

[08 · Diccionarios](../08_diccionarios/README.md) · [Temario](../../README.md#temario) · [10 · Bucles](../10_bucles/README.md)

# 09 · Condicionales

**Ramas, cortocircuito y límites**

Una cadena de `if`, `elif` y `else` elige la primera rama aplicable. Varios `if` independientes pueden ejecutar varias. Coloca primero las condiciones que protegen el acceso a un dato, como `xs and xs[0] > 0`.

## Práctica · Comparaciones encadenadas

**¿Por qué un índice válido en Python puede ser inválido en tu API?**

Una lista de tres elementos permite acceder a `-1` para leer el último. Un cliente de una API podría estar enviando ese número por error. Define el contrato en la frontera de entrada para que un valor negativo no seleccione un registro inesperado.

## Predice la salida

En JavaScript una expresión como `0 <= i < 10` convierte el primer resultado en número. En Python las dos comparaciones comparten el término central.

```python
print(0 <= -1 < 10, 0 <= 9 < 10)
```

<details>
<summary>Comprobar predicción</summary>

```text
False True
```

</details>

## Ejemplo paso a paso

```python
nombres = ["Ada", "Lin", "Sol"]
for i in (-1, 0, 2, 3):
    if 0 <= i < len(nombres):
        print(i, nombres[i])
    else:
        print(i, "fuera")
```

El programa imprime

```text
-1 fuera
0 Ada
2 Sol
3 fuera
```

El límite inferior se incluye y el superior se excluye. La segunda comparación se omite si la primera falla. Esto permite colocar una validación barata a la izquierda. La condición completa ya devuelve un booleano para estos enteros.

## Reto del día

Indica si el índice es válido para una API que prohíbe índices negativos.

Abre [retos/d09.py](../../retos/d09.py) y completa esta definición.

```python
def valido(indice, longitud): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d09 import valido

print(valido(-1, 3))
```

```text
False
```

<details>
<summary>Necesito una pista</summary>

Imagina una colección de longitud cero. Ningún índice debería pasar el filtro.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 9
```

[Leer los casos de prueba](../../pruebas/d09.py) · [Comparar con la solución](../../soluciones/d09.py)

## Repaso sin mirar el código

¿Es lo mismo `0 <= i < n` que `(0 <= i) < n`?

<details>
<summary>Ver respuesta</summary>

En la segunda forma el primer resultado es un booleano que se compara numéricamente con `n`. Por ejemplo, con `i = -1` y `n = 2` se compararía `False < 2` y se aceptaría el índice.

</details>

**Para ir más lejos.** Escribe una validación de intervalo que admita el inicio y excluya el fin. Prueba los dos bordes.

[Documentación de Python](https://docs.python.org/es/3/reference/expressions.html#comparisons)

---

[08 · Diccionarios](../08_diccionarios/README.md) · [Temario](../../README.md#temario) · [10 · Bucles](../10_bucles/README.md)

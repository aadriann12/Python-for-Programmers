[09 · Condicionales](../09_condicionales/README.md) · [Temario](../../README.md#temario) · [11 · Funciones](../11_funciones/README.md)

# 10 · Bucles

**for, while, range, enumerate y zip**

Usa `for` para consumir elementos y `while` para repetir mientras una condición siga siendo cierta. `range(1, 5)` termina en 4. `continue` omite el resto de la vuelta y `break` termina el bucle.

## Práctica · Iterar sin contadores

**¿Cómo detectar que dos columnas se han desalineado?**

Cuando cada precio debe corresponder a un artículo, cortar en la lista más corta puede ocultar un error de importación. `zip` produce tuplas según se consumen. En modo estricto, si un iterable se termina antes que el otro, el error aparece al intentar seguir recorriendo los pares.

## Predice la salida

En un `foreach` de PHP puedes conservar las claves. `enumerate` crea índices nuevos a partir del número indicado. ¿Con qué letra acaba el segundo recorrido?

```python
print(list(enumerate("ab", 1)), list(zip("ab", [1])))
```

<details>
<summary>Comprobar predicción</summary>

```text
[(1, 'a'), (2, 'b')] [('a', 1)]
```

</details>

## Ejemplo paso a paso

```python
pares = zip(["A", "B"], [90], strict=True)
print(next(pares))
try:
    next(pares)
except ValueError:
    print("columnas desiguales")
```

El programa imprime

```text
('A', 90)
columnas desiguales
```

Crear el objeto no consume los datos. `dict` acepta un iterable de pares y lo agota al construir el diccionario. Si una clave se repite conserva el último valor. En este reto las claves de entrada ya son únicas.

## Reto del día

Construye un diccionario con claves únicas de entrada y sus valores. Lanza ValueError si difieren las longitudes.

Abre [retos/d10.py](../../retos/d10.py) y completa esta definición.

```python
def asociar(claves, valores): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d10 import asociar

print(asociar(["té", "pan"], [120, 80]))
```

```text
{'té': 120, 'pan': 80}
```

<details>
<summary>Necesito una pista</summary>

Combina el constructor que acepta pares con el modo estricto. Evita medir los iterables con `len` porque podrían ser generadores.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 10
```

[Leer los casos de prueba](../../pruebas/d10.py) · [Comparar con la solución](../../soluciones/d10.py)

**Fin de bloque.** Prueba el [taller de repaso 1](../../guias/repaso.md#taller-1) antes de seguir.

## Repaso sin mirar el código

¿En qué situación preferirías el comportamiento normal de `zip`?

<details>
<summary>Ver respuesta</summary>

Al etiquetar solo los tres primeros resultados con oro, plata y bronce. Hay más resultados que etiquetas por diseño.

</details>

**Para ir más lejos.** Combina dos listas de longitudes distintas usando `itertools.zip_longest` y una marca de dato faltante. Decide cuándo preferirías lanzar un error.

[Documentación de Python](https://docs.python.org/es/3/library/functions.html#zip)


**Ampliación** · [31 · Generadores](../31_generadores/README.md)

---

[09 · Condicionales](../09_condicionales/README.md) · [Temario](../../README.md#temario) · [11 · Funciones](../11_funciones/README.md)

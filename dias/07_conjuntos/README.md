[06 · Tuplas](../06_tuplas/README.md) · [Temario](../../README.md#temario) · [08 · Diccionarios](../08_diccionarios/README.md)

# 07 · Conjuntos

**Unicidad, pertenencia y operaciones**

Usa `set(xs)` para eliminar duplicados, `x in s` para buscar y `s.add(x)` para añadir. La unión reúne elementos de ambos conjuntos. El orden de recorrido no representa prioridad.

## Práctica · Permisos con conjuntos

**¿Qué permisos faltan para ejecutar una acción?**

Expresa la política antes del algoritmo. La diferencia `A - B` encuentra elementos de A que faltan en B. La intersección `A & B` dice cuáles coinciden. El operador `<=` entre conjuntos pregunta si todos los elementos de la izquierda están incluidos a la derecha.

## Predice la salida

Si conoces `HashSet` o `Set`, compara la diferencia con la intersección. En Python el conjunto vacío se escribe `set()` porque `{}` crea un diccionario.

```python
print({1, 2} - {2, 3}, {1, 2} & {2, 3})
```

<details>
<summary>Comprobar predicción</summary>

```text
{1} {2}
```

</details>

## Ejemplo paso a paso

```python
necesarios = {"leer", "crear"}
concedidos = {"leer", "borrar"}
print(necesarios <= concedidos)
print(sorted(necesarios - concedidos))
print(sorted(concedidos - necesarios))
```

El programa imprime

```text
False
['crear']
['borrar']
```

Intercambiar los operandos cambia permisos que faltan por permisos sobrantes. Los conjuntos eliminan duplicados y no prometen un orden de presentación. `sorted` construye una lista reproducible a partir de sus elementos.

## Reto del día

Devuelve una lista ordenada de permisos requeridos ausentes, sin duplicados.

Abre [retos/d07.py](../../retos/d07.py) y completa esta definición.

```python
def faltan(requeridos, actuales): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d07 import faltan

print(faltan(["ver", "borrar", "crear"], ["ver"]))
```

```text
['borrar', 'crear']
```

<details>
<summary>Necesito una pista</summary>

Convierte ambas entradas en conjuntos. Ordena el resultado después de calcular la diferencia.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 7
```

[Leer los casos de prueba](../../pruebas/d07.py) · [Comparar con la solución](../../soluciones/d07.py)

## Repaso sin mirar el código

¿Por qué la diferencia simétrica `A ^ B` daría un informe incorrecto?

<details>
<summary>Ver respuesta</summary>

Incluye también los permisos sobrantes. En el ejemplo se pediría borrar aunque la operación no lo necesita.

</details>

**Para ir más lejos.** Devuelve en un mismo informe las listas de permisos comunes, ausentes y sobrantes.

[Documentación de Python](https://docs.python.org/es/3/library/stdtypes.html#set-types-set-frozenset)

---

[06 · Tuplas](../06_tuplas/README.md) · [Temario](../../README.md#temario) · [08 · Diccionarios](../08_diccionarios/README.md)

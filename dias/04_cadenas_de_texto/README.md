[03 · Operadores](../03_operadores/README.md) · [Temario](../../README.md#temario) · [05 · Listas](../05_listas/README.md)

# 04 · Cadenas de texto

**Unicode, métodos, formato y cortes**

Las cadenas son inmutables. `nombre.strip().lower()` devuelve texto nuevo. Usa `f"Hola, {nombre}"` para interpolar y `", ".join(nombres)` para unir una secuencia. Los cortes permiten extraer fragmentos.

## Práctica · Texto y cortes

**¿Cómo ocultar parte de un código sin calcular índices a mano?**

En `texto[inicio:fin:paso]` el recorrido termina antes de fin. Omitir un límite permite recorrer hasta el borde. Con paso positivo, `texto[:-2]` y `texto[-2:]` parten la cadena sin solaparse, incluso si es muy corta. Un corte tolera límites fuera de rango. Un acceso individual como `texto[7]` puede lanzar `IndexError`.

## Predice la salida

¿Qué longitud tiene un emoji? Java y JavaScript indexan unidades UTF-16. Python cuenta puntos de código y `strlen` en PHP mide bytes.

```python
print(len("🐍"), "abcdef"[-3:], "abc"[::-1])
```

<details>
<summary>Comprobar predicción</summary>

```text
1 def cba
```

</details>

## Ejemplo paso a paso

```python
for s in ("", "A", "AX", "CLIENTE42"):
    prefijo, final = s[:-2], s[-2:]
    print(repr(prefijo), repr(final), prefijo + final == s)
```

El programa imprime

```text
'' '' True
'' 'A' True
'' 'AX' True
'CLIENTE' '42' True
```

`repr` permite distinguir una cadena vacía de una salida que falta. Multiplicar una cadena por un entero repite el contenido. Para nombres humanos, recuerda que un carácter percibido puede estar compuesto por varios puntos de código.

## Reto del día

Deja visibles los dos últimos caracteres y sustituye los anteriores por asteriscos. Conserva los códigos cortos.

Abre [retos/d04.py](../../retos/d04.py) y completa esta definición.

```python
def ocultar(codigo): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d04 import ocultar

print(ocultar("ABC42"))
```

```text
***42
```

<details>
<summary>Necesito una pista</summary>

Usa la longitud real del prefijo para decidir cuántos asteriscos producir.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 4
```

[Leer los casos de prueba](../../pruebas/d04.py) · [Comparar con la solución](../../soluciones/d04.py)

## Repaso sin mirar el código

¿Por qué `"a"[-2:]` funciona y `"a"[-2]` falla?

<details>
<summary>Ver respuesta</summary>

El corte se ajusta al inicio disponible. El índice exige un elemento que esté dos posiciones antes del final.

</details>

**Para ir más lejos.** Añade un parámetro de longitud visible y prueba el caso cero. Recuerda que `-0` vale cero.

[Documentación de Python](https://docs.python.org/es/3/library/stdtypes.html#common-sequence-operations)

---

[03 · Operadores](../03_operadores/README.md) · [Temario](../../README.md#temario) · [05 · Listas](../05_listas/README.md)

[01 · Introducción a Python](../01_introduccion_a_python/README.md) · [Temario](../../README.md#temario) · [03 · Operadores](../03_operadores/README.md)

# 02 · Variables y funciones integradas

**Asignación, tipos, conversión y valores por defecto**

La asignación vincula un nombre con un objeto. Con `x = "0"` compara `type(x)`, `len(x)`, `int(x)` y `bool(x)`. La conversión a entero interpreta los dígitos. La conversión a booleano comprueba si el texto está vacío.

## Práctica · El cero que desaparece

**¿Cuándo significa cero algo distinto de «sin configurar»?**

Un servicio permite desactivar los reintentos con cero. Si confundes «desactivado» con «sin configurar», volverás a enviar peticiones pese a la decisión del cliente. Decide primero qué valores cuentan como ausentes. `None` representa la ausencia acordada en este ejemplo.

## Predice la salida

En Ruby el cero cuenta como verdadero. En PHP la cadena `"0"` cuenta como falsa. ¿Qué ocurre con ambos valores en Python?

```python
print(0 or 20, bool([]), bool("0"))
```

<details>
<summary>Comprobar predicción</summary>

```text
20 False True
```

</details>

## Ejemplo paso a paso

```python
for x in (None, 0, 2):
    por_verdad = x or 3
    por_ausencia = 3 if x is None else x
    print(x, por_verdad, por_ausencia)
```

El programa imprime

```text
None 3 3
0 3 0
2 2 2
```

`or` evalúa la derecha solo si la izquierda se considera falsa. Devuelve un operando, por eso puedes recibir un entero. La expresión condicional coloca el resultado del caso verdadero antes de `if`. En una firma, `int | None` documenta que la función admite ambos.

## Reto del día

Usa 20 solo si llega None. Conserva el cero.

Abre [retos/d02.py](../../retos/d02.py) y completa esta definición.

```python
def limite(valor: int | None) -> int: ...
```

Uso esperado una vez implementado el reto

```python
from retos.d02 import limite

print(limite(0))
```

```text
0
```

<details>
<summary>Necesito una pista</summary>

Decide qué rama corresponde exactamente a `valor is None`. Un simple `if valor` perdería el cero.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 2
```

[Leer los casos de prueba](../../pruebas/d02.py) · [Comparar con la solución](../../soluciones/d02.py)

## Repaso sin mirar el código

¿Qué devuelve `[] or "vacío"`? ¿Y `"0" or "vacío"`?

<details>
<summary>Ver respuesta</summary>

La primera devuelve `"vacío"`. La segunda conserva `"0"` porque contiene un carácter.

</details>

**Para ir más lejos.** Diseña una configuración donde una cadena vacía desactive el saludo y `None` lo restaure.

[Documentación de Python](https://docs.python.org/es/3/library/stdtypes.html#truth-value-testing)

---

[01 · Introducción a Python](../01_introduccion_a_python/README.md) · [Temario](../../README.md#temario) · [03 · Operadores](../03_operadores/README.md)

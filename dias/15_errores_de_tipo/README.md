[14 · Funciones de orden superior](../14_funciones_de_orden_superior/README.md) · [Temario](../../README.md#temario) · [16 · Fecha y hora](../16_fecha_y_hora/README.md)

# 15 · Errores de tipo

**TypeError, conversión y validación**

Prueba `"3" + 2` y lee la última línea del error. Decide si buscas `int("3") + 2` o `"3" + str(2)`. El primer resultado es 5 y el segundo es texto. Una anotación no realiza esa conversión.

## Práctica · Tipos en ejecución

**¿Hasta dónde llega una anotación de tipo?**

Las anotaciones ayudan al editor y a los analizadores estáticos. El intérprete normal no comprueba por sí solo todos los argumentos de una función anotada. En la frontera con JSON conviene validar los datos reales. Un booleano puede colarse donde esperabas un entero.

## Predice la salida

En Go un booleano no actúa como un entero. Comprueba en Python la diferencia entre pertenecer a una jerarquía y tener un tipo exacto.

```python
print(isinstance(True, int), type(True) is int)
```

<details>
<summary>Comprobar predicción</summary>

```text
True False
```

</details>

## Ejemplo paso a paso

```python
def repetir(x: int) -> int:
    return x * 2


print(repetir(3))
print(repetir("3"))
print(True + 1, True == 1)
```

El programa imprime

```text
6
33
2 True
```

La multiplicación repite la cadena y la suma interpreta `True` como uno. `isinstance` suele ser útil porque admite subclases. Cuando el contrato exige exactamente el tipo incorporado, `type(x) is int` excluye tanto los booleanos como las demás subclases.

## Reto del día

Acepta solo enteros positivos del tipo int exacto. Rechaza booleanos y texto.

Abre [retos/d15.py](../../retos/d15.py) y completa esta definición.

```python
def es_id(x: object) -> bool: ...
```

Uso esperado una vez implementado el reto

```python
from retos.d15 import es_id

print(es_id(True))
```

```text
False
```

<details>
<summary>Necesito una pista</summary>

Coloca primero la comprobación de tipo y aprovecha el cortocircuito de `and` para evitar comparar texto con cero.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 15
```

[Leer los casos de prueba](../../pruebas/d15.py) · [Comparar con la solución](../../soluciones/d15.py)

## Repaso sin mirar el código

¿Qué problema tendría aceptar identificadores mediante `int(x)`?

<details>
<summary>Ver respuesta</summary>

Admitiría cadenas numéricas y booleanos. También truncaría algunos números con decimales. Convertir y validar expresan requisitos distintos.

</details>

**Para ir más lejos.** Compara lo que ocurre al guardar `True` y `1` como claves del mismo diccionario. Investiga el papel de la igualdad y el hash.

[Documentación de Python](https://docs.python.org/es/3/library/typing.html)

---

[14 · Funciones de orden superior](../14_funciones_de_orden_superior/README.md) · [Temario](../../README.md#temario) · [16 · Fecha y hora](../16_fecha_y_hora/README.md)

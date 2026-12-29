[02 · Variables y funciones integradas](../02_variables_y_funciones_integradas/README.md) · [Temario](../../README.md#temario) · [04 · Cadenas de texto](../04_cadenas_de_texto/README.md)

# 03 · Operadores

**Aritmética, comparación y lógica**

Usa `**` para potencias, `%` para el resto y `//` para división entera hacia abajo. Compara `2 ** 3` con `2 ^ 3`, que aplica XOR. Las comparaciones se combinan con `and`, `or` y `not`.

## Práctica · División y resto

**¿En qué día cae un minuto antes de medianoche?**

Al agrupar registros en ventanas fijas, el primer bloque empieza en cero y el anterior termina en −1. Necesitas un cociente que identifique la ventana y un resto que indique el desplazamiento dentro de ella. Con una base positiva, `divmod(n, base)` mantiene ese desplazamiento entre cero y `base - 1`.

## Predice la salida

En C y Java la división entera trunca hacia cero. En Python `/` entre enteros produce un `float` y `//` redondea hacia menos infinito.

```python
print(-7 / 3, -7 // 3, -7 % 3)
```

<details>
<summary>Comprobar predicción</summary>

```text
-2.3333333333333335 -3 2
```

</details>

## Ejemplo paso a paso

```python
for n in (-1, 0, 59, 60):
    horas, minutos = divmod(n, 60)
    print(n, horas, minutos, horas * 60 + minutos)
```

El programa imprime

```text
-1 -1 59 -1
0 0 0 0
59 0 59 59
60 1 0 60
```

La última columna reconstruye la entrada. Para −1 obtenemos −60 + 59. Usar `int(n / 60)` daría cero horas y rompería la interpretación de la ventana anterior. Además, pasar por `float` puede perder precisión con enteros grandes.

## Reto del día

Convierte minutos desde medianoche en (día relativo, minuto del día). Admite tiempos anteriores usando divmod.

Abre [retos/d03.py](../../retos/d03.py) y completa esta definición.

```python
def reloj(minutos): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d03 import reloj

print(reloj(-1))
```

```text
(-1, 1439)
```

<details>
<summary>Necesito una pista</summary>

Cambia la base de 60 a los minutos que hay en 24 horas. Devuelve ambas partes juntas.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 3
```

[Leer los casos de prueba](../../pruebas/d03.py) · [Comparar con la solución](../../soluciones/d03.py)

## Repaso sin mirar el código

¿Cómo representarías −61 segundos en minutos y segundos?

<details>
<summary>Ver respuesta</summary>

Como `(-2, 59)`. Dos minutos antes del origen más 59 segundos.

</details>

**Para ir más lejos.** Comprueba las dos propiedades del cociente y el resto para todos los enteros entre −3000 y 3000.

[Documentación de Python](https://docs.python.org/es/3/library/functions.html#divmod)

---

[02 · Variables y funciones integradas](../02_variables_y_funciones_integradas/README.md) · [Temario](../../README.md#temario) · [04 · Cadenas de texto](../04_cadenas_de_texto/README.md)

[16 · Fecha y hora](../16_fecha_y_hora/README.md) · [Temario](../../README.md#temario) · [18 · Expresiones regulares](../18_expresiones_regulares/README.md)

# 17 · Manejo de excepciones

**try, except, else, finally y raise**

Aísla la operación que puede fallar en `try`. Captura errores concretos con `except`, procesa el éxito en `else` y reserva `finally` para limpieza. Usa `raise` para señalar que una entrada viola el contrato.

## Práctica · Excepciones precisas

**¿Qué excepciones pertenecen a tu contrato?**

Una cadena mal escrita es un error esperado al procesar un formulario. Que un componente entregue una lista cuando prometió una cadena puede indicar un defecto de programación. `ValueError` y `TypeError` permiten separar estos casos. Captura cerca de la operación que puede fallar.

## Predice la salida

La función `parseInt` de JavaScript puede aceptar un prefijo. `int` de Python exige una conversión válida del texto completo. ¿Qué ocurre con los espacios?

```python
print(int(" 42 "))
```

<details>
<summary>Comprobar predicción</summary>

```text
42
```

</details>

## Ejemplo paso a paso

```python
for dato in ("17", "17px", None):
    try:
        numero = int(dato)
    except ValueError:
        print("formato")
    except TypeError:
        print("tipo")
    else:
        print("válido", numero)
```

El programa imprime

```text
válido 17
formato
tipo
```

`else` se ejecuta solo cuando el bloque protegido termina normalmente. Un fallo en ese apartado no lo capturan los `except` anteriores. Si necesitas añadir contexto conservando la causa usa `raise ValueError("fila inválida") from error` dentro del manejador.

## Reto del día

Devuelve int(texto) o None si falla por formato. Deja pasar TypeError cuando llega None.

Abre [retos/d17.py](../../retos/d17.py) y completa esta definición.

```python
def numero(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d17 import numero

print(numero("42px"))
```

```text
None
```

<details>
<summary>Necesito una pista</summary>

Para este reto solo necesitas uno de los dos manejadores. Deja que el otro error alcance al llamador.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 17
```

[Leer los casos de prueba](../../pruebas/d17.py) · [Comparar con la solución](../../soluciones/d17.py)

## Repaso sin mirar el código

¿Por qué `except Exception` resultaría demasiado amplio aquí?

<details>
<summary>Ver respuesta</summary>

También ocultaría los tipos incorrectos y otros fallos que deberían investigarse en origen.

</details>

**Para ir más lejos.** Procesa varias líneas numeradas con `enumerate` e informa de las que tienen formato inválido.

[Documentación de Python](https://docs.python.org/es/3/tutorial/errors.html#handling-exceptions)

---

[16 · Fecha y hora](../16_fecha_y_hora/README.md) · [Temario](../../README.md#temario) · [18 · Expresiones regulares](../18_expresiones_regulares/README.md)

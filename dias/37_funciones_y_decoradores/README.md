[36 · SQLite y parámetros](../36_sqlite_y_parametros/README.md) · [Temario](../../README.md#temario) · [38 · Concurrencia asíncrona](../38_concurrencia_asincrona/README.md)

# 37 · Funciones y decoradores

**¿Cómo añadir comportamiento sin alterar cada función?**

Una función puede aceptar otra y devolver una tercera que recuerde la original. Esta última conserva acceso a las variables del ámbito exterior mediante un cierre. Con `@decorador` se sustituye el nombre de la función por el resultado de decorarla al definirla.

## Predice la salida

En JavaScript puedes envolver un callback en otra función. Aquí se usa el mismo principio. ¿Se duplica el texto o la longitud?

```python
def doble(fn):
    return lambda x: 2 * fn(x)


print(doble(len)("abc"))
```

<details>
<summary>Comprobar predicción</summary>

```text
6
```

</details>

## Ejemplo paso a paso

```python
from functools import wraps


def trazar(fn):
    @wraps(fn)
    def llamada(*args, **kwargs):
        print("Ejecutando", fn.__name__)
        return fn(*args, **kwargs)

    return llamada


@trazar
def sumar(a, b=1):
    return a + b


print(sumar(2, b=5), sumar.__name__)
```

El programa imprime

```text
Ejecutando sumar
7 sumar
```

La función exterior devuelve la envoltura sin invocarla. En la llamada, `*args` y `**kwargs` recogen los argumentos y luego los expanden para la función original. `wraps` conserva atributos de introspección, entre ellos el nombre y la documentación.

## Reto del día

Crea un decorador que devuelva None ante ValueError y propague otros errores. Conserva metadatos y admite argumentos nombrados.

Abre [retos/d37.py](../../retos/d37.py) y completa esta definición.

```python
def seguro(fn): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d37 import seguro

print(seguro(int)("texto"))
```

```text
None
```

<details>
<summary>Necesito una pista</summary>

Protege con `try` la invocación interna. El decorador exterior debe seguir devolviendo una función aunque nunca llegue a invocarse.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 37
```

[Leer los casos de prueba](../../pruebas/d37.py) · [Comparar con la solución](../../soluciones/d37.py)

## Repaso sin mirar el código

¿Qué problema tendría escribir `return llamada()` al final del decorador?

<details>
<summary>Ver respuesta</summary>

Ejecutaría la función durante la decoración, probablemente sin los argumentos necesarios. Su resultado ocuparía el lugar de la función.

</details>

**Para ir más lejos.** Añade un contador de llamadas por función con `nonlocal` y comprueba que dos funciones decoradas tengan contadores independientes.

[Documentación de Python](https://docs.python.org/es/3/library/functools.html#functools.wraps)

---

[36 · SQLite y parámetros](../36_sqlite_y_parametros/README.md) · [Temario](../../README.md#temario) · [38 · Concurrencia asíncrona](../38_concurrencia_asincrona/README.md)

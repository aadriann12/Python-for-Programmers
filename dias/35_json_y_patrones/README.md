[34 · CSV y dinero](../34_csv_y_dinero/README.md) · [Temario](../../README.md#temario) · [36 · SQLite y parámetros](../36_sqlite_y_parametros/README.md)

# 35 · JSON y patrones

**¿Cómo decidir qué hacer con un evento JSON?**

Separar sintaxis y estructura simplifica los errores. `json.loads` transforma el texto en valores de Python. Después, `match` prueba patrones en orden y ejecuta el primer caso que encaja. Una cadena literal exige un valor concreto y `str(x)` exige una cadena que queda enlazada a x.

## Predice la salida

`JSON.parse` de JavaScript y `json_decode` de PHP tienen su equivalente en `json.loads`. Observa la representación de los nulos y booleanos.

```python
import json

print(json.loads("[null,true,0]"))
```

<details>
<summary>Comprobar predicción</summary>

```text
[None, True, 0]
```

</details>

## Ejemplo paso a paso

```python
import json


def etiqueta(texto):
    match json.loads(texto):
        case {"accion": "abrir", "ruta": str(r)} if r:
            return r
        case _:
            return "desconocido"


print(etiqueta('{"accion":"abrir","ruta":"/inicio","id":9}'))
print(etiqueta('{"accion":"abrir","ruta":3}'))
```

El programa imprime

```text
/inicio
desconocido
```

La guarda `if r` se evalúa después de extraer la ruta. El patrón permite la clave adicional id. El comodín `_` recoge los demás documentos válidos. Si el texto está roto el analizador falla antes de evaluar los patrones.

## Reto del día

Lee JSON y devuelve el nombre de un objeto con tipo "alta" y nombre de tipo str. Para cualquier otra forma válida devuelve None. Propaga errores de sintaxis.

Abre [retos/d35.py](../../retos/d35.py) y completa esta definición.

```python
def evento(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d35 import evento

print(evento('{"tipo": "alta", "nombre": "Ada"}'))
```

```text
Ada
```

<details>
<summary>Necesito una pista</summary>

El reto admite cualquier cadena como nombre, incluso vacía. Revisa si necesitas la guarda del ejemplo.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 35
```

[Leer los casos de prueba](../../pruebas/d35.py) · [Comparar con la solución](../../soluciones/d35.py)

## Repaso sin mirar el código

¿Equivalen un JSON con `null` y un JSON truncado?

<details>
<summary>Ver respuesta</summary>

`null` es un documento válido y se convierte en `None`. Un texto truncado puede provocar `JSONDecodeError`, subclase de `ValueError`.

</details>

**Para ir más lejos.** Añade un caso para una baja con identificador de tipo entero exacto y rechaza booleanos.

[Documentación de Python](https://docs.python.org/es/3/reference/compound_stmts.html#the-match-statement)

---

[34 · CSV y dinero](../34_csv_y_dinero/README.md) · [Temario](../../README.md#temario) · [36 · SQLite y parámetros](../36_sqlite_y_parametros/README.md)

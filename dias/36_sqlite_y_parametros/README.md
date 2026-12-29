[35 · JSON y patrones](../35_json_y_patrones/README.md) · [Temario](../../README.md#temario) · [37 · Funciones y decoradores](../37_funciones_y_decoradores/README.md)

# 36 · SQLite y parámetros

**¿Dónde acaban los datos y empieza una consulta SQL?**

Usa marcadores `?` en una sentencia fija y entrega los valores a `execute` por separado. El controlador se ocupa de vincular cada valor con su marcador, incluidas las comillas que pueda contener. `fetchone` devuelve una fila o `None` cuando no quedan filas.

## Predice la salida

Como en PDO o JDBC, los parámetros se pasan por separado. Observa si el resultado de una sola columna es directamente el entero.

```python
import sqlite3

db = sqlite3.connect(":memory:")
print(db.execute("SELECT ?", (42,)).fetchone())
db.close()
```

<details>
<summary>Comprobar predicción</summary>

```text
(42,)
```

</details>

## Ejemplo paso a paso

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE ventas (zona TEXT, total INTEGER)")
    db.execute("INSERT INTO ventas VALUES (?, ?)", ("sur", 8))
    for zona in ("sur", "norte"):
        fila = db.execute(
            "SELECT SUM(total) FROM ventas WHERE zona = ?", (zona,)
        ).fetchone()
        print(fila)
```

El programa imprime

```text
(8,)
(None,)
```

Sin `GROUP BY` la consulta agregada devuelve una fila incluso cuando no hay coincidencias. Su primer campo será `None` en ese caso. `COALESCE(SUM(total), 0)` fija un cero en SQL. El ejemplo cierra su propia conexión. La del reto pertenece al llamador.

## Reto del día

En movimientos(cliente TEXT, importe INTEGER), suma importes del cliente exacto o devuelve 0. Usa parámetros y deja abierta la conexión recibida.

Abre [retos/d36.py](../../retos/d36.py) y completa esta definición.

```python
def saldo(db, cliente): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d36 import saldo

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE movimientos (cliente TEXT, importe INTEGER)")
db.executemany("INSERT INTO movimientos VALUES (?, ?)", [("Ana", 10), ("Ana", -3)])
print(saldo(db, "Ana"))
db.close()
```

```text
7
```

<details>
<summary>Necesito una pista</summary>

Pasa `(cliente,)` como segundo argumento. Extrae el campo cero de la fila antes de devolverlo.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 36
```

[Leer los casos de prueba](../../pruebas/d36.py) · [Comparar con la solución](../../soluciones/d36.py)

## Repaso sin mirar el código

¿Qué cambia al escribir `(cliente)` sin coma?

<details>
<summary>Ver respuesta</summary>

Solo agrupas una expresión. Si es texto, el controlador puede interpretar cada carácter como un parámetro independiente.

</details>

**Para ir más lejos.** Obtén los totales de todos los clientes con una consulta agrupada y ordénalos por importe descendente.

[Documentación de Python](https://docs.python.org/es/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)

---

[35 · JSON y patrones](../35_json_y_patrones/README.md) · [Temario](../../README.md#temario) · [37 · Funciones y decoradores](../37_funciones_y_decoradores/README.md)

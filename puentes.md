# Del código que conoces al que escribirías en Python

[Volver al curso](README.md)

## 1. Extraer nombres de clientes activos

Supón que todos los registros incluyen un booleano y un nombre. Para la entrada Ana activa, Luis inactivo y Eva activa, esperamos Ana y Eva en ese orden.

**Java 17** con un record Cliente

```java
var nombres = clientes.stream()
    .filter(Cliente::activo)
    .map(Cliente::nombre)
    .toList();
```

**JavaScript**

```js
const nombres = clientes.filter(c => c.activo).map(c => c.nombre);
```

**PHP 8** con arrays asociativos

```php
$nombres = array_column(
    array_filter($clientes, fn($c) => $c['activo']),
    'nombre'
);
```

**Python** con diccionarios

```python
clientes = [
    {"nombre": "Ana", "activo": True},
    {"nombre": "Luis", "activo": False},
    {"nombre": "Eva", "activo": True},
]
nombres = [c["nombre"] for c in clientes if c["activo"]]
```

Lee la comprensión desde el centro. Recorres clientes, descartas los inactivos y proyectas el nombre. Si falta la clave, Python lanza KeyError. Usa `c.get("activo", False)` solo si el contrato permite interpretar un dato ausente como falso.

Si únicamente buscas al primero, evita construir la lista entera.

```python
primero = next((c["nombre"] for c in clientes if c["activo"]), None)
```

Los paréntesis crean un generador y next pide un elemento. El segundo argumento evita StopIteration cuando nadie cumple la condición. Practícalo en los días [13](dias/13_comprension_de_listas/README.md) y [31](dias/31_generadores/README.md).

## 2. Acumular importes en céntimos

| Lenguaje | Actualizar el total de una clave |
| --- | --- |
| Java | `totales.merge(id, importe, Integer::sum)` |
| JavaScript | `totales.set(id, (totales.get(id) ?? 0) + importe)` |
| PHP | `$totales[$id] = ($totales[$id] ?? 0) + $importe` |
| Python | `totales[id_cliente] = totales.get(id_cliente, 0) + importe` |

En Python también puedes expresar la política de inicialización una vez.

```python
from collections import defaultdict

totales = defaultdict(int)
for cliente, importe in [("Ana", 100), ("Ana", 50)]:
    totales[cliente] += importe
print(dict(totales))  # {'Ana': 150}
```

Consultar `totales["Eva"]` inserta la clave con cero. Consultar `totales.get("Eva")` devuelve None y no inserta nada. Decide si una consulta debería alterar el informe del [día 30](dias/30_conclusiones_y_proyecto_final/README.md).

## 3. Traducir hábitos de trabajo

| Operación | Java | JS | PHP | Python |
| --- | --- | --- | --- | --- |
| Longitud de una lista | `xs.size()` | `xs.length` | `count($xs)` | `len(xs)` |
| Añadir al final | `xs.add(x)` | `xs.push(x)` | `$xs[] = $x` | `xs.append(x)` |
| Buscar en secuencia | `xs.contains(x)` | `xs.includes(x)` | `in_array($x, $xs, true)` | `x in xs` |
| Clave presente | `m.containsKey(k)` | `m.has(k)` | `array_key_exists($k, $m)` | `k in m` |
| Manejar errores | `catch` | `catch` | `catch` | `except` |
| Receptor | `this` | `this` | `$this` | `self` explícito |
| Dependencias | Maven | npm | Composer | pip dentro de un entorno virtual |

Son equivalencias de uso. Comprueba los valores devueltos antes de encadenar llamadas. Por ejemplo, `push` devuelve la nueva longitud en JS, `append` devuelve None y `add` de ArrayList devuelve true.

## 4. Del método estático al módulo

Si diseñaras una clase Utilidades con métodos estáticos en Java, prueba a colocar las funciones directamente en un archivo. En este repositorio puedes ejecutar desde la raíz

```bash
python3 -c "from soluciones.d03 import reloj; print(reloj(-1))"
```

El resultado es `(-1, 1439)`. El archivo d03.py es el módulo. Para añadir un punto de entrada sin ejecutar la aplicación al importar, mira la guarda al final de [cli.py](cli.py).

Para aislar futuros paquetes en Linux o macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip --version
.venv/bin/python estudiar.py 3 --soluciones
```

En Windows usa `.venv\Scripts\python.exe` en los dos últimos comandos. Puedes invocar el intérprete directamente sin activar el entorno.

## 5. Elegir la herramienta según el problema

| Patrón de origen | En Python | Qué conviene comprobar |
| --- | --- | --- |
| `std::vector` de C++ o `Array` de Swift | `list` y `xs.copy()` | La asignación comparte referencias. La copia superficial conserva los elementos interiores. |
| `v, ok := m[k]` de Go | `m.get(k), k in m` | Una clave presente puede valer `None`. |
| `Option<T>` de Rust o `T?` de Kotlin | `T \| None` | La anotación no impide usar el dato sin validar. |
| `Where` y `Select` de LINQ | `(f(x) for x in xs if p(x))` | El generador se agota al recorrerlo. |
| `compact` de Ruby | `[x for x in xs if x is not None]` | Conserva los ceros y los booleanos falsos. |
| `strlen` de C para texto UTF-8 sin bytes nulos | `len(s.encode("utf-8"))` | Los bytes y los puntos de código pueden tener cantidades distintas. |
| Propiedad opcional de TypeScript | `NotRequired[str]` en un `TypedDict` | Omitir una propiedad y asignarle un valor nulo son operaciones distintas. |

[Elige una de las doce rutas](README.md#elige-tu-lenguaje) o [comprueba tus conocimientos](guias/diagnostico.md).

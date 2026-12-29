[Temario](../README.md#temario) · [Guía de estudio](empezar.md)

# Talleres de repaso

Resuelve cada taller en un archivo de práctica y pega las comprobaciones debajo de tu función. Ejecuta el archivo con Python. Si un `assert` falla, revisa el primer caso que no cumple el contrato. Después compara con la propuesta desplegable.

## Taller 1

**Auditoría de accesos · Días 1 a 10**

Recibes dos columnas paralelas con nombres únicos y permisos concedidos. Escribe `auditar(nombres, permisos, requeridos)`. Devuelve un diccionario que incluya únicamente a quienes les faltan permisos. Ordena la lista de permisos ausentes de cada persona y exige columnas de igual longitud.

```python
assert auditar(["Ada", "Lin"], [["ver"], ["ver", "editar"]], ["editar", "ver"]) == {
    "Ada": ["editar"]
}
assert auditar([], [], ["ver"]) == {}
assert auditar(["Sol"], [[]], ["z", "a", "a"]) == {"Sol": ["a", "z"]}
try:
    auditar(["Ada"], [], [])
except ValueError:
    pass
else:
    raise AssertionError("Se perdieron filas")
```

<details>
<summary>Una solución y sus decisiones</summary>

```python
def auditar(nombres, permisos, requeridos):
    requisitos = set(requeridos)
    informe = {}
    for nombre, actuales in zip(nombres, permisos, strict=True):
        pendientes = requisitos - set(actuales)
        if pendientes:
            informe[nombre] = sorted(pendientes)
    return informe
```

El conjunto de requisitos se construye una vez, incluso si llega como generador. La diferencia se calcula en la dirección que indica qué falta. El modo estricto impide omitir usuarios silenciosamente.

</details>

Pistas en [conjuntos](../dias/07_conjuntos/README.md), [diccionarios](../dias/08_diccionarios/README.md) e [iteración](../dias/10_bucles/README.md). Continúa en el [día 11](../dias/11_funciones/README.md).

## Taller 2

**Lectura de sensores · Días 11 a 20**

Escribe un generador `lecturas(lineas)` que reciba cadenas en formato `sensor=entero`. Permite espacios alrededor de ambos campos. Descarta los registros sin separador, sin nombre o con valores que `int` no acepte. Conserva negativos y ceros. El consumidor puede detenerse tras la primera lectura.

```python
assert list(lecturas([" a = -3 ", "b=0", "b=n/a", "=2", "sin dato"])) == [
    ("a", -3),
    ("b", 0),
]


def fuente():
    yield "x=5"
    raise AssertionError("Se consumió más entrada de la necesaria")


assert next(lecturas(fuente())) == ("x", 5)
```

<details>
<summary>Una solución y sus decisiones</summary>

```python
def lecturas(lineas):
    for linea in lineas:
        nombre, separador, valor = linea.partition("=")
        nombre = nombre.strip()
        if not separador or not nombre:
            continue
        try:
            numero = int(valor)
        except ValueError:
            continue
        yield nombre, numero
```

`partition` devuelve tres partes aunque falte el separador. `int` acepta espacios exteriores. El `yield` permite que la segunda prueba consuma una sola fila. Si utilizas una lista intermedia, la fuente lanza el error deliberado.

</details>

Pistas en [excepciones](../dias/17_manejo_de_excepciones/README.md) y [generadores](../dias/31_generadores/README.md). Continúa en el [día 21](../dias/21_clases_y_objetos/README.md).

## Revisión del proyecto final

Antes de dar por terminado el [informe de pedidos](../dias/30_conclusiones_y_proyecto_final/README.md), comprueba estos puntos.

- [ ] Puedo explicar por qué un cliente con importe cero debe figurar en la salida.
- [ ] Distingo un error de sintaxis JSON de un documento válido con forma incorrecta.
- [ ] Puedo procesar una fuente de un único recorrido sin llamar a `len`.
- [ ] Sé por qué no conviene capturar cualquier excepción alrededor de toda la aplicación.
- [ ] He añadido en [las pruebas](../pruebas/d30.py) un caso con dos nombres que difieren solo en mayúsculas.

**Un día después**, intenta reproducir el taller que más te costó sin consultar el archivo anterior. **Una semana después**, traduce a Python una función de tu lenguaje habitual y escribe tres pruebas antes de implementarla.

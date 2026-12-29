[29 · Creación de APIs](../29_creacion_de_apis/README.md) · [Temario](../../README.md#temario)

# 30 · Conclusiones y proyecto final

**Integración, validación y repaso**

Recupera lo aprendido con diccionarios, iteradores, archivos, excepciones y JSON. Antes de programar, define qué datos aceptarás y qué harás con los inválidos. Al terminar compara tu solución con la referencia y completa la [revisión final](../../guias/repaso.md).

## Práctica · Proyecto · informe de pedidos

**¿Cómo transformar un archivo de pedidos en un informe fiable?**

En JSON Lines cada línea es un documento completo. Si una falla, la siguiente sigue siendo procesable. Divide tu trabajo en tres decisiones. Primero intenta decodificar una línea. Después valida la estructura y los tipos. Solo cuando el pedido sea válido modifica los totales. Mantén un único contador para todos los rechazos.

## Predice la salida

`json.dumps` produce texto para la salida de la aplicación. Compáralo con la representación habitual de un diccionario de Python y fíjate en las comillas.

```python
import json

print(json.dumps({"Ana": 125}, sort_keys=True))
```

<details>
<summary>Comprobar predicción</summary>

```text
{"Ana": 125}
```

</details>

## Ejemplo paso a paso

```python
import json

for linea in ('{"importe": 0}', '{"importe": true}', "null", "roto"):
    try:
        dato = json.loads(linea)
    except json.JSONDecodeError:
        print("sintaxis")
        continue
    match dato:
        case {"importe": n} if type(n) is int and n >= 0:
            print("importe válido", n)
        case _:
            print("estructura o valor")
```

El programa imprime

```text
importe válido 0
estructura o valor
estructura o valor
sintaxis
```

Un importe de cero crea una entrada de cliente. Un booleano se rechaza aunque sea subclase de entero. El coste de leer una vez es proporcional al texto procesado y la memoria depende del número de clientes distintos y de la línea más larga. El adaptador de terminal se encarga de abrir y cerrar el archivo.

## Reto del día

Procesa JSON Lines en una pasada. Cada pedido válido tiene cliente de tipo str con texto tras strip e importe entero no negativo en céntimos. Recorta el nombre, conserva mayúsculas, agrupa y suma. Rechaza booleanos. Cuenta cada línea inválida, incluso vacía o con JSON roto, y sigue. Devuelve un diccionario con totales y errores. Ejecuta también la CLI del índice.

Abre [retos/d30.py](../../retos/d30.py) y completa esta definición.

```python
def informe(lineas): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d30 import informe

print(informe(['{"cliente":"Ana","importe":50}', "roto"]))
```

```text
{'totales': {'Ana': 50}, 'errores': 1}
```

<details>
<summary>Necesito una pista</summary>

Combina los días 08, 15, 17 y 26. Normaliza el nombre antes de usarlo como clave. Incrementa el contador exactamente una vez por cada línea rechazada, sin dejar que una misma línea pase por dos ramas.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 30
```

[Leer los casos de prueba](../../pruebas/d30.py) · [Comparar con la solución](../../soluciones/d30.py)

### Comprueba la aplicación completa

Abre [los seis pedidos](../../datos/pedidos.jsonl) y clasifícalos a mano. Los importes de Ana se agrupan tras quitar los espacios. Leo se conserva con saldo cero. Las líneas 3, 4 y 6 se descartan por tipo, sintaxis y signo, respectivamente.

```bash
python3 cli.py datos/pedidos.jsonl
```

Salida esperada

```json
{"errores": 3, "totales": {"Ana": 350, "Leo": 0}}
```

El [adaptador de terminal](../../cli.py) elige tu función por defecto. Añade `--solucion` para comparar el resultado con la referencia.

## Repaso sin mirar el código

¿Por qué recibir un iterable de líneas en vez de pedir la ruta dentro de la función?

<details>
<summary>Ver respuesta</summary>

Puedes probar la transformación con listas, iteradores o archivos en memoria. Además puedes reutilizarla con la entrada estándar y separar los errores de apertura de los errores de datos.

</details>

**Para ir más lejos.** Implementa un modo estricto en la CLI. Ante el primer rechazo escribe el número de línea en stderr y termina con código 1. Conserva el comportamiento normal por defecto.

[Documentación de Python](https://docs.python.org/es/3/library/json.html#json.loads)

---

[29 · Creación de APIs](../29_creacion_de_apis/README.md) · [Temario](../../README.md#temario)

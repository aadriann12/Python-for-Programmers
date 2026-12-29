[Inicio](../README.md) · [Diagnóstico](diagnostico.md) · [Primer tema](../dias/01_introduccion_a_python/README.md)

# Tu primera sesión

Necesitas Python 3.11 o posterior, una terminal y un editor de texto. Las pruebas usan la biblioteca estándar. El ejemplo opcional del día 25 requiere pandas. Si solo quieres leer, puedes recorrer las lecciones y desplegar las respuestas en GitHub.

## 1. Comprueba el intérprete

En Linux y macOS ejecuta `python3 --version`. En Windows usa `py -3 --version` y sustituye `python3` por `py -3` en los ejemplos. Si ya tienes un entorno virtual activo puedes usar `python`.

Si la versión es anterior a 3.11, instala una versión reciente desde [python.org](https://www.python.org/downloads/) o el gestor de paquetes de tu sistema. Los ejercicios de UTC y TOML usan funciones incorporadas a partir de 3.11.

## 2. Consigue una copia

- **Con Git.** Abre **Code → HTTPS**, copia la URL y escribe `git clone` seguido de un espacio y la URL. Puedes añadir `curso-python` al final como nombre de carpeta.
- **Sin Git.** Usa **Code → Download ZIP**, descomprime el archivo y abre la carpeta extraída.

Abre una terminal en la carpeta que contiene [estudiar.py](../estudiar.py). Comprueba que ves `dias`, `retos` y `pruebas` al ejecutar `ls` o `dir`.

```bash
python3 estudiar.py 1 --soluciones
```

Si aparece `1/1 retos superados`, la solución de referencia funciona en tu equipo. Ahora cambia a tu versión.

## 3. Completa un ejercicio

1. Abre [el día 1](../dias/01_introduccion_a_python/README.md). Tapa mentalmente la salida y anota tu predicción.
2. En [retos/d01.py](../retos/d01.py), conserva la firma y reemplaza la línea `raise NotImplementedError` por tu implementación. En las plantillas de clase sustituye `pass` y añade los decoradores que correspondan.
3. Guarda los cambios y ejecuta `python3 estudiar.py 1`.
4. Si falla, busca el nombre del caso y la última línea de la traza. En `assertEqual(obtenido, esperado)` el resultado de tu código va a la izquierda. Ejecuta `python3 estudiar.py 1 --pista` si te bloqueas.
5. Cuando pase, explica por qué funciona antes de mirar [la referencia](../soluciones/d01.py). Puede haber más de una implementación correcta.

**Ejemplo de diagnóstico.** Si en el día 2 ves `AssertionError: 20 != 0` en `test_cero`, tu función ha aplicado el valor por defecto a una configuración explícita. Prueba `bool(0)` y `0 is None` en la consola y compara los resultados.

## 4. Retoma el curso

| Acción | Comando |
| --- | --- |
| Consultar el estado de todos los retos | `python3 estudiar.py --progreso` |
| Probar un ejercicio y ver los detalles | `python3 estudiar.py 8` |
| Pedir una pista | `python3 estudiar.py 8 --pista` |
| Comprobar la referencia de ese día | `python3 estudiar.py 8 --soluciones` |
| Ejecutar todas tus pruebas | `python3 estudiar.py` |
| Validar todas las soluciones | `python3 estudiar.py --soluciones` |
| Probar la aplicación terminada | `python3 cli.py datos/pedidos.jsonl --solucion` |

El resumen vuelve a ejecutar los ejercicios que has editado. El progreso está en tus archivos. Guarda una copia si cambias de equipo. Una plantilla intacta figura como pendiente. La evaluación completa devuelve un código de error mientras quede trabajo. El resumen admite pendientes y avisa si detecta fallos.

## Sintaxis de bolsillo

```python
def etiquetas(nombres: list[str], *, prefijo: str = "@") -> list[str]:
    resultado = []
    for nombre in nombres:
        if nombre:
            resultado.append(f"{prefijo}{nombre.lower()}")
    return resultado


print(etiquetas(["Ada", "", "Lin"], prefijo="#"))
```

- Los dos puntos abren un bloque. Usa cuatro espacios por nivel y alinea `return` con el `for` para esperar a que termine todo el recorrido.
- `def` define una función. Los tipos tras los parámetros y la flecha documentan el contrato. El asterisco exige pasar `prefijo` por nombre.
- `if nombre` descarta la cadena vacía. Una f-string evalúa las expresiones entre llaves. La salida es `['#ada', '#lin']`.
- Para experimentar, abre `python3` y pega un bloque cada vez. Termina una definición con una línea vacía. En un archivo no necesitas ese paso.

## Entorno virtual opcional

Si quieres aislar el intérprete, crea una carpeta local e invoca su ejecutable. No hace falta activar el entorno ni instalar paquetes para este curso.

**Linux y macOS**

```bash
python3 -m venv .venv
.venv/bin/python estudiar.py 1 --soluciones
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe estudiar.py 1 --soluciones
```

## Errores habituales

| Mensaje o síntoma | Qué revisar |
| --- | --- |
| `can't open file 'estudiar.py'` | Abre la terminal en la raíz del proyecto. |
| `IndentationError` | Comprueba los bloques y evita mezclar tabuladores con espacios. |
| `ModuleNotFoundError: tomllib` | Comprueba la versión del intérprete que ejecuta la terminal. |
| La marca sigue en Pendiente | Guarda el archivo de `retos` y retira la instrucción provisional. |
| El ejercicio 38 devuelve `TimeoutError` | Comprueba si estás esperando cada consulta antes de iniciar la siguiente. |
| Todo pasa sin haber hecho el reto | Comprueba si has usado `--soluciones` por accidente. |

[Elegir mi ruta](../README.md#elige-tu-lenguaje) · [Empezar el día 1](../dias/01_introduccion_a_python/README.md)

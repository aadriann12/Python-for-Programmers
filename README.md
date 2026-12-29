# Python for Programmers

**Español** · [English course](english/README.md)

Learn Python in 30 days through the programming language you already know. 12 language tracks, 109 automated tests, hands-on challenges and a final project. English and Spanish.

## Python para programadores

**Aprende Python en 30 días a partir del lenguaje que ya conoces.** Un curso en español para quienes ya programan y quieren entender cómo se comporta Python, escribir código idiomático y detectar errores al migrar.

[Empezar ahora](dias/01.md) · [Elegir mi lenguaje](#elige-tu-lenguaje) · [Hacer el diagnóstico](guias/diagnostico.md) · [Ver el temario](#temario) · [Probar el proyecto](#proyecto-final)

**Python 3.11+** · 30 retos · 109 pruebas automáticas · 2 talleres · Sin dependencias externas

## ¿Qué imprime este código?

```python
tablero = [[0] * 3] * 2
tablero[0][1] = 7
print(tablero)
```

<details>
<summary>Ver la respuesta y cómo corregirlo</summary>

```text
[[0, 7, 0], [0, 7, 0]]
```

Has editado una celda y el siete aparece en las dos filas. Al multiplicar la lista exterior se repite la referencia a la misma fila. Para que cada fila sea independiente, constrúyela en cada vuelta.

```python
tablero = [[0] * 3 for _ in range(2)]
tablero[0][1] = 7
print(tablero)  # [[0, 7, 0], [0, 0, 0]]
```

Pruébalo en el [reto del día 5](dias/05.md).

</details>

## Elige tu lenguaje

Cada ruta compara el mismo problema en dos lenguajes y recomienda cinco lecciones para empezar. Puedes saltar entre temas o seguir los 30 días en orden.

| Si vienes de… | Empieza comparando… |
| --- | --- |
| [JavaScript](rutas/javascript.md) · [TypeScript](rutas/typescript.md) | Ausencia, objetos, anotaciones y promesas |
| [Java](rutas/java.md) · [Kotlin](rutas/kotlin.md) · [C#](rutas/csharp.md) | Streams, LINQ, clases de datos y valores nulos |
| [PHP](rutas/php.md) · [Ruby](rutas/ruby.md) | Claves, colecciones y condiciones |
| [C](rutas/c.md) · [C++](rutas/cpp.md) · [Rust](rutas/rust.md) | División, copias, recursos e iteradores |
| [Go](rutas/go.md) · [Swift](rutas/swift.md) | Mapas, errores, opcionales y semántica de valor |

**¿Vienes de otro lenguaje?** Resuelve el [diagnóstico de cinco preguntas](guias/diagnostico.md) y sigue los temas en los que falle tu intuición. También tienes una [guía de equivalencias](puentes.md).

## Tu primer reto

1. [Prepara el entorno](guias/empezar.md) o descarga este repositorio desde **Code → Download ZIP** y descomprímelo.
2. Lee [Valores e identidad](dias/01.md). Predice la salida y abre la explicación.
3. Edita [retos/d01.py](retos/d01.py) y sustituye `raise NotImplementedError` por tu código.
4. Abre la terminal en la raíz del proyecto y ejecuta el primer comando. Usa los dos siguientes cuando te hagan falta.

```bash
python3 estudiar.py 1
python3 estudiar.py 1 --pista
python3 estudiar.py --progreso
```

En Windows puedes usar `py -3` en lugar de `python3`. Tu progreso se calcula a partir de tus archivos locales. Para entender un fallo, abre los [casos de prueba](pruebas/d01.py) y compara tu versión con la [solución de referencia](soluciones/d01.py).

## Temario

Cada lección incluye una predicción, un ejemplo resuelto, un reto con pista, una pregunta de repaso y una ampliación opcional.

### 1. Valores y colecciones

| Lección | Pregunta clave | Reto |
| --- | --- | --- |
| [01 · Valores e identidad](dias/01.md) | ¿Por qué cambia mi copia? | [Practicar](retos/d01.py) |
| [02 · El cero que desaparece](dias/02.md) | ¿Cuándo significa cero algo distinto de «sin configurar»? | [Practicar](retos/d02.py) |
| [03 · División y resto](dias/03.md) | ¿En qué día cae un minuto antes de medianoche? | [Practicar](retos/d03.py) |
| [04 · Texto y cortes](dias/04.md) | ¿Cómo ocultar parte de un código sin calcular índices a mano? | [Practicar](retos/d04.py) |
| [05 · Listas compartidas](dias/05.md) | ¿Cómo construir una cuadrícula con filas independientes? | [Practicar](retos/d05.py) |
| [06 · Desempaquetado](dias/06.md) | ¿Cómo separar campos de longitud variable? | [Practicar](retos/d06.py) |
| [07 · Permisos con conjuntos](dias/07.md) | ¿Qué permisos faltan para ejecutar una acción? | [Practicar](retos/d07.py) |
| [08 · Diccionarios y ausencia](dias/08.md) | ¿Cómo distinguir una clave ausente de un valor explícito? | [Practicar](retos/d08.py) |
| [09 · Comparaciones encadenadas](dias/09.md) | ¿Por qué un índice válido en Python puede ser inválido en tu API? | [Practicar](retos/d09.py) |
| [10 · Iterar sin contadores](dias/10.md) | ¿Cómo detectar que dos columnas se han desalineado? | [Practicar](retos/d10.py) |

**Taller 1** · [Auditoría de accesos](guias/repaso.md#taller-1)

### 2. Funciones y flujos de datos

| Lección | Pregunta clave | Reto |
| --- | --- | --- |
| [11 · Argumentos mutables](dias/11.md) | ¿Por qué recuerda una función llamadas anteriores? | [Practicar](retos/d11.py) |
| [12 · Módulos y rutas](dias/12.md) | ¿Cómo separar código reutilizable del arranque de un programa? | [Practicar](retos/d12.py) |
| [13 · Comprensiones](dias/13.md) | ¿Cómo traducir una cadena de filtros y transformaciones? | [Practicar](retos/d13.py) |
| [14 · Ordenación estable](dias/14.md) | ¿Cómo ordenar una clasificación que mezcla dos sentidos? | [Practicar](retos/d14.py) |
| [15 · Tipos en ejecución](dias/15.md) | ¿Hasta dónde llega una anotación de tipo? | [Practicar](retos/d15.py) |
| [16 · Fechas con zona](dias/16.md) | ¿Cómo comparar eventos que llegan desde husos distintos? | [Practicar](retos/d16.py) |
| [17 · Excepciones precisas](dias/17.md) | ¿Qué excepciones pertenecen a tu contrato? | [Practicar](retos/d17.py) |
| [18 · Regex de cadena completa](dias/18.md) | ¿Tu patrón valida todo el identificador? | [Practicar](retos/d18.py) |
| [19 · Archivos y recursos](dias/19.md) | ¿Cómo leer archivos grandes sin olvidarse de cerrarlos? | [Practicar](retos/d19.py) |
| [20 · Generadores](dias/20.md) | ¿Cómo procesar un flujo sin conocer su tamaño? | [Practicar](retos/d20.py) |

**Taller 2** · [Lectura de sensores](guias/repaso.md#taller-2)

### 3. Modelos y aplicaciones

| Lección | Pregunta clave | Reto |
| --- | --- | --- |
| [21 · Clases de datos](dias/21.md) | ¿Necesitas escribir un constructor para cada modelo? | [Practicar](retos/d21.py) |
| [22 · Objetos y protocolos](dias/22.md) | ¿Qué hace que un objeto funcione en un bucle? | [Practicar](retos/d22.py) |
| [23 · Entornos y paquetes](dias/23.md) | ¿Qué Python ejecuta realmente tu proyecto? | [Practicar](retos/d23.py) |
| [24 · Agrupar datos](dias/24.md) | ¿Cómo agrupar eventos y resolver empates? | [Practicar](retos/d24.py) |
| [25 · CSV y dinero](dias/25.md) | ¿Cómo sumar importes si hay comas dentro del texto? | [Practicar](retos/d25.py) |
| [26 · JSON y patrones](dias/26.md) | ¿Cómo decidir qué hacer con un evento JSON? | [Practicar](retos/d26.py) |
| [27 · SQLite y parámetros](dias/27.md) | ¿Dónde acaban los datos y empieza una consulta SQL? | [Practicar](retos/d27.py) |
| [28 · Funciones y decoradores](dias/28.md) | ¿Cómo añadir comportamiento sin alterar cada función? | [Practicar](retos/d28.py) |
| [29 · Concurrencia asíncrona](dias/29.md) | ¿Cómo solapar esperas y conservar el orden de entrada? | [Practicar](retos/d29.py) |
| [30 · Proyecto · informe de pedidos](dias/30.md) | ¿Cómo transformar un archivo de pedidos en un informe fiable? | [Practicar](retos/d30.py) |

## Proyecto final

Construye una [herramienta de terminal](dias/30.md) que lea pedidos en JSON Lines, agrupe importes en céntimos y cuente registros inválidos sin interrumpir el procesamiento. Puedes ver el resultado desde el primer día con los [datos de ejemplo](datos/pedidos.jsonl).

```bash
python3 cli.py datos/pedidos.jsonl --solucion
```

```json
{"errores": 3, "totales": {"Ana": 350, "Leo": 0}}
```

Cuando termines, retira `--solucion` para probar tu implementación y pasa la [lista de revisión](guias/repaso.md#revisión-del-proyecto-final).

## Participa

¿Habrías resuelto un ejercicio de otra forma en tu lenguaje? Puedes [proponer una ruta, corregir una explicación o añadir una prueba](CONTRIBUTING.md). Para profundizar, consulta el [tutorial oficial](https://docs.python.org/es/3/tutorial/) y la [biblioteca estándar](https://docs.python.org/es/3/library/).

El formato de 30 días se inspira en [30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python) de Asabeneh Yetayeh. Los ejemplos, las explicaciones y los retos de este curso se han diseñado para personas con experiencia en otros lenguajes.

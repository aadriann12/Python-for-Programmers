# Python for Programmers

**Español** · [English course](english/README.md)

Learn Python in 30 days through the programming language you already know. 12 language tracks, 133 automated tests, hands-on challenges and a final project. English and Spanish.

## Python para programadores

**Aprende Python en 30 días a partir del lenguaje que ya conoces.** Un curso en español para quienes ya programan y quieren entender cómo se comporta Python, escribir código idiomático y detectar errores al migrar.

[Empezar ahora](dias/01_introduccion_a_python/README.md) · [Elegir mi lenguaje](#elige-tu-lenguaje) · [Hacer el diagnóstico](guias/diagnostico.md) · [Ver el temario](#temario) · [Probar el proyecto](#proyecto-final)

**Python 3.11+** · 30 temas + 8 ampliaciones · 133 pruebas automáticas · 2 talleres · Pandas opcional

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

Pruébalo en el [reto del día 5](dias/05_listas/README.md).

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
2. Lee [Valores e identidad](dias/01_introduccion_a_python/README.md). Predice la salida y abre la explicación.
3. Edita [retos/d01.py](retos/d01.py) y sustituye `raise NotImplementedError` por tu código.
4. Abre la terminal en la raíz del proyecto y ejecuta el primer comando. Usa los dos siguientes cuando te hagan falta.

```bash
python3 estudiar.py 1
python3 estudiar.py 1 --pista
python3 estudiar.py --progreso
```

En Windows puedes usar `py -3` en lugar de `python3`. Tu progreso se calcula a partir de tus archivos locales. Para entender un fallo, abre los [casos de prueba](pruebas/d01.py) y compara tu versión con la [solución de referencia](soluciones/d01.py).

## Temario

Los 30 días siguen el orden de [30 Days of Python](https://github.com/Asabeneh/30-Days-Of-Python). Cada tema tiene su propia carpeta. Los ejercicios 31 a 38 son opcionales.

| Día y tema | Contenido | Reto |
| --- | --- | --- |
| [01 · Introducción a Python](dias/01_introduccion_a_python/README.md) | Intérprete, scripts, nombres e identidad | [Practicar](retos/d01.py) |
| [02 · Variables y funciones integradas](dias/02_variables_y_funciones_integradas/README.md) | Asignación, tipos, conversión y valores por defecto | [Practicar](retos/d02.py) |
| [03 · Operadores](dias/03_operadores/README.md) | Aritmética, comparación y lógica | [Practicar](retos/d03.py) |
| [04 · Cadenas de texto](dias/04_cadenas_de_texto/README.md) | Unicode, métodos, formato y cortes | [Practicar](retos/d04.py) |
| [05 · Listas](dias/05_listas/README.md) | Índices, mutación y copias | [Practicar](retos/d05.py) |
| [06 · Tuplas](dias/06_tuplas/README.md) | Inmutabilidad, empaquetado y desempaquetado | [Practicar](retos/d06.py) |
| [07 · Conjuntos](dias/07_conjuntos/README.md) | Unicidad, pertenencia y operaciones | [Practicar](retos/d07.py) |
| [08 · Diccionarios](dias/08_diccionarios/README.md) | Claves, valores y acceso seguro | [Practicar](retos/d08.py) |
| [09 · Condicionales](dias/09_condicionales/README.md) | Ramas, cortocircuito y límites | [Practicar](retos/d09.py) |
| [10 · Bucles](dias/10_bucles/README.md) | for, while, range, enumerate y zip | [Practicar](retos/d10.py) |
| [11 · Funciones](dias/11_funciones/README.md) | Parámetros, retorno y argumentos opcionales | [Practicar](retos/d11.py) |
| [12 · Módulos](dias/12_modulos/README.md) | Importación, biblioteca estándar y rutas | [Practicar](retos/d12.py) |
| [13 · Comprensión de listas](dias/13_comprension_de_listas/README.md) | Transformación, filtrado y expresiones | [Practicar](retos/d13.py) |
| [14 · Funciones de orden superior](dias/14_funciones_de_orden_superior/README.md) | Callbacks, lambda, map, filter y sorted | [Practicar](retos/d14.py) |
| [15 · Errores de tipo](dias/15_errores_de_tipo/README.md) | TypeError, conversión y validación | [Practicar](retos/d15.py) |
| [16 · Fecha y hora](dias/16_fecha_y_hora/README.md) | datetime, intervalos y zonas horarias | [Practicar](retos/d16.py) |
| [17 · Manejo de excepciones](dias/17_manejo_de_excepciones/README.md) | try, except, else, finally y raise | [Practicar](retos/d17.py) |
| [18 · Expresiones regulares](dias/18_expresiones_regulares/README.md) | Patrones, búsqueda y validación | [Practicar](retos/d18.py) |
| [19 · Manejo de archivos](dias/19_manejo_de_archivos/README.md) | Apertura, lectura, escritura y cierre | [Practicar](retos/d19.py) |
| [20 · Gestor de paquetes de Python](dias/20_gestor_de_paquetes_de_python/README.md) | pip, dependencias y pyproject.toml | [Practicar](retos/d20.py) |
| [21 · Clases y objetos](dias/21_clases_y_objetos/README.md) | Instancias, atributos, métodos y dataclasses | [Practicar](retos/d21.py) |
| [22 · Extracción de datos web](dias/22_extraccion_de_datos_web/README.md) | HTML, etiquetas y atributos | [Practicar](retos/d22.py) |
| [23 · Entornos virtuales](dias/23_entornos_virtuales/README.md) | venv, activación e intérpretes | [Practicar](retos/d23.py) |
| [24 · Estadística](dias/24_estadistica/README.md) | Media, mediana y valores extremos | [Practicar](retos/d24.py) |
| [25 · Pandas](dias/25_pandas/README.md) | DataFrame, selección y agrupación | [Practicar](retos/d25.py) |
| [26 · Desarrollo web con Python](dias/26_desarrollo_web_con_python/README.md) | HTTP, rutas y HTML | [Practicar](retos/d26.py) |
| [27 · Python con MongoDB](dias/27_python_con_mongodb/README.md) | Documentos, colecciones y consultas | [Practicar](retos/d27.py) |
| [28 · Consumo de APIs](dias/28_consumo_de_apis/README.md) | Peticiones, estados HTTP y JSON | [Practicar](retos/d28.py) |
| [29 · Creación de APIs](dias/29_creacion_de_apis/README.md) | Endpoints, métodos y respuestas | [Practicar](retos/d29.py) |
| [30 · Conclusiones y proyecto final](dias/30_conclusiones_y_proyecto_final/README.md) | Integración, validación y repaso | [Practicar](retos/d30.py) |

[Talleres de repaso](guias/repaso.md)

### Ampliaciones

| Día y tema | Contenido | Reto |
| --- | --- | --- |
| [31 · Generadores](dias/31_generadores/README.md) | Ampliación | [Practicar](retos/d31.py) |
| [32 · Objetos y protocolos](dias/32_objetos_y_protocolos/README.md) | Ampliación | [Practicar](retos/d32.py) |
| [33 · Agrupar datos](dias/33_agrupar_datos/README.md) | Ampliación | [Practicar](retos/d33.py) |
| [34 · CSV y dinero](dias/34_csv_y_dinero/README.md) | Ampliación | [Practicar](retos/d34.py) |
| [35 · JSON y patrones](dias/35_json_y_patrones/README.md) | Ampliación | [Practicar](retos/d35.py) |
| [36 · SQLite y parámetros](dias/36_sqlite_y_parametros/README.md) | Ampliación | [Practicar](retos/d36.py) |
| [37 · Funciones y decoradores](dias/37_funciones_y_decoradores/README.md) | Ampliación | [Practicar](retos/d37.py) |
| [38 · Concurrencia asíncrona](dias/38_concurrencia_asincrona/README.md) | Ampliación | [Practicar](retos/d38.py) |

## Proyecto final

Construye una [herramienta de terminal](dias/30_conclusiones_y_proyecto_final/README.md) que lea pedidos en JSON Lines, agrupe importes en céntimos y cuente registros inválidos sin interrumpir el procesamiento. Puedes ver el resultado desde el primer día con los [datos de ejemplo](datos/pedidos.jsonl).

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

[19 · Manejo de archivos](../19_manejo_de_archivos/README.md) · [Temario](../../README.md#temario) · [21 · Clases y objetos](../21_clases_y_objetos/README.md)

# 20 · Gestor de paquetes de Python

**pip, dependencias y pyproject.toml**

Usa `python3 -m pip --version` para identificar el instalador y `python3 -m pip list` para consultar paquetes. Un proyecto declara su nombre y dependencias en la tabla project de pyproject.toml. Prueba `python3 -m pip show pandas` antes de instalar nada. En el día 23 aislarás el entorno.

## Práctica · Entornos y paquetes

**¿Qué Python ejecuta realmente tu proyecto?**

Un entorno virtual tiene su propio intérprete de entrada y su conjunto de paquetes. La activación cambia la búsqueda de comandos de la terminal. También puedes invocar directamente el ejecutable del entorno. Comprueba `sys.executable` si el editor encuentra una dependencia pero la terminal falla.

## Inspecciona los paquetes instalados

Este código lee los metadatos de tu entorno actual. La lista depende de los paquetes que hayas instalado.

```python
from importlib.metadata import distributions

packages = sorted(
    dist.metadata["Name"] for dist in distributions() if dist.metadata["Name"]
)
print(packages[:5])
```

## Ejemplo paso a paso

```python
import tomllib

texto = '[project]\nname = "agenda"\nrequires-python = ">=3.11"'
config = tomllib.loads(texto)
print(config["project"])
print(config["project"]["requires-python"])
```

El programa imprime

```text
{'name': 'agenda', 'requires-python': '>=3.11'}
>=3.11
```

Esta tabla TOML se convierte en un diccionario anidado. `tomllib.loads` recibe texto y `tomllib.load` recibe un archivo abierto en modo binario. Leer los metadatos de un proyecto no instala sus dependencias. Consulta también la guía de instalación del curso.

## Reto del día

Usa tomllib para leer project.name de una cadena TOML. Propaga KeyError si falta. Prueba también python3 -m venv .venv desde la raíz.

Abre [retos/d20.py](../../retos/d20.py) y completa esta definición.

```python
def proyecto(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d20 import proyecto

print(proyecto('[project]\nname = "agenda"'))
```

```text
agenda
```

<details>
<summary>Necesito una pista</summary>

Tras analizar el texto, accede directamente a las dos claves obligatorias para que una ausencia lance `KeyError`.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 20
```

[Leer los casos de prueba](../../pruebas/d20.py) · [Comparar con la solución](../../soluciones/d20.py)

[Comandos de entorno para Windows, macOS y Linux](../../guias/empezar.md#entorno-virtual-opcional)

## Repaso sin mirar el código

¿Por qué ejecutar `python -m pip` en lugar de confiar en un comando `pip` aislado?

<details>
<summary>Ver respuesta</summary>

El intérprete elegido carga su módulo pip. Así sabes en qué entorno estás instalando los paquetes.

</details>

**Para ir más lejos.** Crea un entorno con `python3 -m venv .venv`. Compara `sys.executable` dentro y fuera de él.

[Documentación de Python](https://docs.python.org/es/3/library/tomllib.html)


[Taller 2](../../guias/repaso.md#taller-2)

---

[19 · Manejo de archivos](../19_manejo_de_archivos/README.md) · [Temario](../../README.md#temario) · [21 · Clases y objetos](../21_clases_y_objetos/README.md)

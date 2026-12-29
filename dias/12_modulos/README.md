[11 · Funciones](../11_funciones/README.md) · [Temario](../../README.md#temario) · [13 · Comprensión de listas](../13_comprension_de_listas/README.md)

# 12 · Módulos

**Importación, biblioteca estándar y rutas**

Un archivo puede agrupar funciones reutilizables. `import math` conserva el espacio de nombres para `math.sqrt(9)`. `from math import sqrt` permite llamar directamente a `sqrt(9)`. Evita nombrar tus archivos como módulos existentes.

## Práctica · Módulos y rutas

**¿Cómo separar código reutilizable del arranque de un programa?**

Un archivo `.py` puede ofrecer funciones directamente. Al importarlo se ejecuta el código de nivel superior, así que abrir archivos o iniciar una CLI ahí sorprendería a quien solo quiere reutilizar una función. La guarda del ejemplo limita la demostración a la ejecución directa.

## Predice la salida

Si usas `Path.Combine` en C#, observa cómo `pathlib` combina segmentos con el operador `/`. ¿Qué parte del último segmento conservará `stem`?

```python
from pathlib import Path

print((Path("src") / "app.py").stem)
```

<details>
<summary>Comprobar predicción</summary>

```text
app
```

</details>

## Ejemplo paso a paso

```python
from pathlib import Path


def describir(nombre):
    ruta = Path(nombre)
    return ruta.name, ruta.stem, ruta.suffixes


if __name__ == "__main__":
    print(describir("copias/mayo.tar.gz"))
```

El programa imprime

```text
('mayo.tar.gz', 'mayo.tar', ['.tar', '.gz'])
```

`Path` representa una ruta según el sistema operativo. Estas propiedades operan sobre su forma escrita aunque el archivo no exista. `name` incluye las extensiones, `stem` quita la última y `suffixes` enumera los sufijos. Usa `PureWindowsPath` para interpretar barras de Windows desde otro sistema.

## Reto del día

Devuelve el nombre sin directorios ni última extensión. Importa Path en tu módulo.

Abre [retos/d12.py](../../retos/d12.py) y completa esta definición.

```python
def base(ruta): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d12 import base

print(base("datos/ventas.tar.gz"))
```

```text
ventas.tar
```

<details>
<summary>Necesito una pista</summary>

Crea un `Path` con la entrada y elige una de las tres propiedades anteriores. No necesitas abrir el archivo.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 12
```

[Leer los casos de prueba](../../pruebas/d12.py) · [Comparar con la solución](../../soluciones/d12.py)

## Repaso sin mirar el código

¿Por qué `nombre.split(".")[0]` es frágil?

<details>
<summary>Ver respuesta</summary>

Podría cortar en un directorio con punto, perder sufijos intermedios o devolver una cadena vacía para `.env`.

</details>

**Para ir más lejos.** Guarda el ejemplo en un módulo temporal, impórtalo y ejecútalo directamente. Compara cuándo se imprime el resultado.

[Documentación de Python](https://docs.python.org/es/3/library/pathlib.html#pathlib.PurePath.stem)

---

[11 · Funciones](../11_funciones/README.md) · [Temario](../../README.md#temario) · [13 · Comprensión de listas](../13_comprension_de_listas/README.md)

[18 · Expresiones regulares](../18_expresiones_regulares/README.md) · [Temario](../../README.md#temario) · [20 · Gestor de paquetes de Python](../20_gestor_de_paquetes_de_python/README.md)

# 19 · Manejo de archivos

**Apertura, lectura, escritura y cierre**

El modo `r` lee, `a` añade y `w` reemplaza el contenido existente. Declara la codificación al trabajar con texto. Con `with` el archivo se cierra al salir del bloque.

## Práctica · Archivos y recursos

**¿Cómo leer archivos grandes sin olvidarse de cerrarlos?**

Un objeto archivo es iterable. En modo texto entrega una cadena por línea, normalmente con su salto final. `with` llama al método de salida del gestor de contexto al abandonar el bloque, incluso si hay un retorno o una excepción. Puedes practicar con un archivo en memoria.

## Predice la salida

`with` cubre casos parecidos a `using` de C# y `try-with-resources` de Java. Antes de abrir un archivo en disco, comprueba qué partes del texto conserva el iterador.

```python
from io import StringIO

print(list(StringIO("uno\ndos")))
```

<details>
<summary>Comprobar predicción</summary>

```text
['uno\n', 'dos']
```

</details>

## Ejemplo paso a paso

```python
from io import StringIO

with StringIO("hola\n  \nfin") as entrada:
    for i, linea in enumerate(entrada, 1):
        print(i, repr(linea), bool(linea.strip()))
print(entrada.closed)
```

El programa imprime

```text
1 'hola\n' True
2 '  \n' False
3 'fin' True
True
```

`strip()` elimina espacios en blanco de ambos extremos y produce una cadena vacía cuando no queda contenido. En disco, `open(ruta, encoding="utf-8")` hace explícita la decodificación. Evita `readlines()` si solo necesitas contar y descartar.

## Reto del día

Cuenta las líneas que contienen algún carácter distinto de espacio en blanco. Lee en UTF-8 y propaga FileNotFoundError.

Abre [retos/d19.py](../../retos/d19.py) y completa esta definición.

```python
def contar(ruta): ...
```

Uso esperado una vez implementado el reto desde la raíz, con el [archivo de ejemplo](../../datos/notas.txt)

```python
from retos.d19 import contar

print(contar("datos/notas.txt"))
```

```text
2
```

<details>
<summary>Necesito una pista</summary>

Suma una unidad por cada línea que sobreviva al filtro. El último registro puede llegar sin salto de línea.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 19
```

[Leer los casos de prueba](../../pruebas/d19.py) · [Comparar con la solución](../../soluciones/d19.py)

## Repaso sin mirar el código

¿Por qué `if linea` contaría una línea en blanco?

<details>
<summary>Ver respuesta</summary>

El salto de línea es un carácter y la cadena que lo contiene tiene longitud uno.

</details>

**Para ir más lejos.** Devuelve también el número de la primera línea no vacía, manteniendo una sola pasada.

[Documentación de Python](https://docs.python.org/es/3/tutorial/inputoutput.html#reading-and-writing-files)

---

[18 · Expresiones regulares](../18_expresiones_regulares/README.md) · [Temario](../../README.md#temario) · [20 · Gestor de paquetes de Python](../20_gestor_de_paquetes_de_python/README.md)

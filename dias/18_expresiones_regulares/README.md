[17 · Manejo de excepciones](../17_manejo_de_excepciones/README.md) · [Temario](../../README.md#temario) · [19 · Manejo de archivos](../19_manejo_de_archivos/README.md)

# 18 · Expresiones regulares

**Patrones, búsqueda y validación**

Con `re`, `search` encuentra la primera coincidencia, `findall` recoge todas y `sub` reemplaza. Las cadenas con prefijo r conservan las barras del patrón. Elige `fullmatch` si debe coincidir todo el campo.

## Práctica · Regex de cadena completa

**¿Tu patrón valida todo el identificador?**

Para extraer una parte de un mensaje usa `search`. Para validar el campo completo usa `fullmatch`. La función devuelve un objeto de coincidencia o `None`, así que envuélvela en `bool` si la interfaz promete un booleano. Ten en cuenta qué alfabeto permite tu contrato.

## Predice la salida

El método `matches` de Java también exige consumir todo el texto. Comprueba si basta con que coincida una letra al principio.

```python
import re

print(bool(re.fullmatch(r"[a-z]+", "a1")))
```

<details>
<summary>Comprobar predicción</summary>

```text
False
```

</details>

## Ejemplo paso a paso

```python
import re

for dato in ("42", "ref42", "４２"):
    encontrado = re.search(r"\d{2}", dato)
    valido = re.fullmatch(r"[0-9]{2}", dato)
    print(dato, bool(encontrado), bool(valido))
```

El programa imprime

```text
42 True True
ref42 True False
４２ True False
```

Los dígitos de ancho completo son dígitos Unicode. Un sistema externo que solo admite ASCII podría rechazarlos. Los corchetes enumeran una clase de caracteres y las llaves acotan las repeticiones del elemento anterior.

## Reto del día

Acepta dos mayúsculas ASCII, un guion y tres dígitos ASCII exactos.

Abre [retos/d18.py](../../retos/d18.py) y completa esta definición.

```python
def ticket(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d18 import ticket

print(ticket("AB-007"))
```

```text
True
```

<details>
<summary>Necesito una pista</summary>

Coloca el guion fuera de los corchetes y especifica las repeticiones de letras y números por separado.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 18
```

[Leer los casos de prueba](../../pruebas/d18.py) · [Comparar con la solución](../../soluciones/d18.py)

## Repaso sin mirar el código

¿Qué ocurriría con un salto de línea final?

<details>
<summary>Ver respuesta</summary>

Con `fullmatch` y este patrón la validación falla porque queda un carácter fuera del patrón.

</details>

**Para ir más lejos.** Usa grupos con nombre para extraer el prefijo y el número. Conserva los ceros iniciales.

[Documentación de Python](https://docs.python.org/es/3/library/re.html#re.fullmatch)

---

[17 · Manejo de excepciones](../17_manejo_de_excepciones/README.md) · [Temario](../../README.md#temario) · [19 · Manejo de archivos](../19_manejo_de_archivos/README.md)

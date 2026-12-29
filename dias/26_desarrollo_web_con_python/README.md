[25 · Pandas](../25_pandas/README.md) · [Temario](../../README.md#temario) · [27 · Python con MongoDB](../27_python_con_mongodb/README.md)

# 26 · Desarrollo web con Python

**HTTP, rutas y HTML**

Un servidor recibe un método y una ruta y devuelve estado, cabeceras y cuerpo. En una página HTML, los valores del usuario deben escaparse antes de interpolarlos en texto. Separa la función que construye la página del servidor que la entrega.

## Predice la salida

```python
from html import escape

print(f"<p>{escape('A & B')}</p>")
```

<details>
<summary>Comprobar predicción</summary>

```text
<p>A &amp; B</p>
```

</details>

## Reto del día

Devuelve un encabezado h1 con el nombre escapado como contenido HTML.

[retos/d26.py](../../retos/d26.py)

```python
def page(name): ...
```

<details>
<summary>Necesito una pista</summary>

Usa escape del módulo html antes de interpolar.

</details>

```bash
python3 estudiar.py 26
```

[Pruebas](../../pruebas/d26.py) · [Solución](../../soluciones/d26.py)

## Repaso

¿Por qué escapar los datos antes de componer la página?

<details>
<summary>Respuesta</summary>

Se conserva el marcado de la plantilla y el navegador muestra el nombre como texto.

</details>

---

[25 · Pandas](../25_pandas/README.md) · [Temario](../../README.md#temario) · [27 · Python con MongoDB](../27_python_con_mongodb/README.md)

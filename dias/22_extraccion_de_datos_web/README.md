[21 · Clases y objetos](../21_clases_y_objetos/README.md) · [Temario](../../README.md#temario) · [23 · Entornos virtuales](../23_entornos_virtuales/README.md)

# 22 · Extracción de datos web

**HTML, etiquetas y atributos**

Separa la descarga del análisis. Practica con HTML local para repetir las pruebas sin red. HTMLParser emite eventos de apertura, contenido y cierre. En una web real respeta las condiciones de uso y limita la frecuencia de peticiones.

## Predice la salida

```python
from html.parser import HTMLParser


class Tags(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag, dict(attrs))


Tags().feed('<a href="/blog">Blog</a>')
```

<details>
<summary>Comprobar predicción</summary>

```text
a {'href': '/blog'}
```

</details>

## Reto del día

Extrae los href no vacíos de enlaces a en orden, conservando duplicados.

[retos/d22.py](../../retos/d22.py)

```python
def links(html): ...
```

<details>
<summary>Necesito una pista</summary>

Convierte los atributos en un diccionario dentro de handle_starttag.

</details>

```bash
python3 estudiar.py 22
```

[Pruebas](../../pruebas/d22.py) · [Solución](../../soluciones/d22.py)

## Repaso

¿Qué pasa si un sitio cambia el texto visible pero conserva el href?

<details>
<summary>Respuesta</summary>

El resultado no cambia porque solo leemos atributos de apertura.

</details>

---

[21 · Clases y objetos](../21_clases_y_objetos/README.md) · [Temario](../../README.md#temario) · [23 · Entornos virtuales](../23_entornos_virtuales/README.md)

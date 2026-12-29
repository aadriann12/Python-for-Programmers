[33 · Agrupar datos](../33_agrupar_datos/README.md) · [Temario](../../README.md#temario) · [35 · JSON y patrones](../35_json_y_patrones/README.md)

# 34 · CSV y dinero

**¿Cómo sumar importes si hay comas dentro del texto?**

Un CSV puede citar campos que contienen delimitadores e incluso saltos de línea. `csv.DictReader` interpreta esas reglas y usa la primera fila como cabecera. Los importes llegan como texto. Pásalos directamente a `Decimal` para evitar introducir previamente la aproximación de un número binario.

## Predice la salida

Como `BigDecimal` de Java, `Decimal` admite texto como entrada. ¿Se imprimirán igual las dos sumas?

```python
from decimal import Decimal

print(Decimal("0.1") + Decimal("0.2"), 0.1 + 0.2)
```

<details>
<summary>Comprobar predicción</summary>

```text
0.3 0.30000000000000004
```

</details>

## Ejemplo paso a paso

```python
import csv
from decimal import Decimal
from io import StringIO

datos = 'producto,precio\n"café, grande",1.20\nté,0.30'
for fila in csv.DictReader(StringIO(datos)):
    print(fila["producto"], Decimal(fila["precio"]) * 2)
```

El programa imprime

```text
café, grande 2.40
té 0.60
```

El formato decimal conserva los ceros de escala en estos productos. Las operaciones siguen sujetas al contexto de precisión. Si lees desde disco, abre el CSV con `newline=""` y su codificación. Para sumar un iterable vacío, el valor inicial de `sum` determina el tipo devuelto.

## Reto del día

Suma la columna importe de un CSV con cabecera. Devuelve Decimal incluso sin filas.

Abre [retos/d34.py](../../retos/d34.py) y completa esta definición.

```python
def factura(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d34 import factura

print(factura("importe\n0.10\n0.20"))
```

```text
0.30
```

<details>
<summary>Necesito una pista</summary>

El nombre de la columna del reto es `importe`. Inicializa la suma con `Decimal("0")`.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 34
```

[Leer los casos de prueba](../../pruebas/d34.py) · [Comparar con la solución](../../soluciones/d34.py)

## Repaso sin mirar el código

¿Por qué `Decimal(0.1)` difiere de `Decimal("0.1")`?

<details>
<summary>Ver respuesta</summary>

El primero recibe un valor que ya pasó por la representación binaria de float. El segundo interpreta directamente el decimal escrito.

</details>

**Para ir más lejos.** Agrupa las facturas por moneda. Evita mezclar monedas y decide cuándo aplicar el redondeo.

[Documentación de Python](https://docs.python.org/es/3/library/csv.html#csv.DictReader)

---

[33 · Agrupar datos](../33_agrupar_datos/README.md) · [Temario](../../README.md#temario) · [35 · JSON y patrones](../35_json_y_patrones/README.md)

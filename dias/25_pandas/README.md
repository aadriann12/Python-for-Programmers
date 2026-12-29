[24 · Estadística](../24_estadistica/README.md) · [Temario](../../README.md#temario) · [26 · Desarrollo web con Python](../26_desarrollo_web_con_python/README.md)

# 25 · Pandas

**DataFrame, selección y agrupación**

En el entorno del día 23 instala `python -m pip install pandas` para ejecutar el ejemplo. Cada fila del DataFrame representa una venta y cada columna una variable. Agrupa por zona, selecciona el importe y suma cada grupo. El reto prepara los registros antes de cargarlos.

## Predice la salida

```python
import pandas as pd

sales = pd.DataFrame.from_records(
    [{"zone": "A", "amount": 2}, {"zone": "B", "amount": 4}, {"zone": "A", "amount": 3}]
)
print(sales.groupby("zone")["amount"].sum().to_dict())
```

<details>
<summary>Comprobar predicción</summary>

```text
{'A': 5, 'B': 4}
```

</details>

## Reto del día

Prepara una lista de diccionarios para DataFrame.from_records. Cada pareja contiene zone y amount. Omite importes None y conserva ceros.

[retos/d25.py](../../retos/d25.py)

```python
def records(rows): ...
```

<details>
<summary>Necesito una pista</summary>

Combina desempaquetado y comprensión de listas. Pasa el resultado a pd.DataFrame.from_records para comprobarlo.

</details>

```bash
python3 estudiar.py 25
```

[Pruebas](../../pruebas/d25.py) · [Solución](../../soluciones/d25.py)

## Repaso

¿Cuántas filas quedan tras agrupar por zona en el ejemplo?

<details>
<summary>Respuesta</summary>

Dos, una por cada zona distinta. Los importes de A se suman.

</details>

**Ampliación** · [34 · CSV y dinero](../34_csv_y_dinero/README.md)

## Prueba tus registros con pandas

Tras resolver el ejercicio ejecuta este ejemplo desde la raíz. Compara los resultados antes y después del filtro.

```python
import pandas as pd
from retos.d25 import records

df = pd.DataFrame.from_records(records([("A", 2), ("A", None), ("B", 0), ("A", 3)]))
print(df.groupby("zone")["amount"].sum().to_dict())
print(df.loc[df["amount"] > 0, "zone"].tolist())
```

```text
{'A': 5, 'B': 0}
['A', 'A']
```

---

[24 · Estadística](../24_estadistica/README.md) · [Temario](../../README.md#temario) · [26 · Desarrollo web con Python](../26_desarrollo_web_con_python/README.md)

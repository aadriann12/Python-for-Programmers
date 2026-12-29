[23 · Entornos virtuales](../23_entornos_virtuales/README.md) · [Temario](../../README.md#temario) · [25 · Pandas](../25_pandas/README.md)

# 24 · Estadística

**Media, mediana y valores extremos**

La media reparte el total entre todas las observaciones. La mediana toma el centro de la serie ordenada o promedia los dos valores centrales. Compara ambas con un tiempo de respuesta extremo para observar cómo cambia la tendencia central.

## Predice la salida

```python
from statistics import mean, median

values = [10, 11, 12, 103]
print(mean(values), median(values))
```

<details>
<summary>Comprobar predicción</summary>

```text
34 11.5
```

</details>

## Reto del día

Devuelve la pareja media y mediana de una secuencia numérica. Para la secuencia vacía devuelve None.

[retos/d24.py](../../retos/d24.py)

```python
def summary(values): ...
```

<details>
<summary>Necesito una pista</summary>

Importa mean y median del módulo statistics.

</details>

```bash
python3 estudiar.py 24
```

[Pruebas](../../pruebas/d24.py) · [Solución](../../soluciones/d24.py)

## Repaso

¿Qué medida cambia menos al sustituir 103 por 1003?

<details>
<summary>Respuesta</summary>

La mediana sigue siendo 11,5 porque los dos valores centrales no cambian.

</details>

**Ampliación** · [33 · Agrupar datos](../33_agrupar_datos/README.md)

---

[23 · Entornos virtuales](../23_entornos_virtuales/README.md) · [Temario](../../README.md#temario) · [25 · Pandas](../25_pandas/README.md)

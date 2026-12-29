[15 · Errores de tipo](../15_errores_de_tipo/README.md) · [Temario](../../README.md#temario) · [17 · Manejo de excepciones](../17_manejo_de_excepciones/README.md)

# 16 · Fecha y hora

**datetime, intervalos y zonas horarias**

`date` representa una fecha, `datetime` añade la hora y `timedelta` mide una duración. Resta dos fechas para obtener el intervalo. Al intercambiar eventos incluye el desplazamiento UTC.

## Práctica · Fechas con zona

**¿Cómo comparar eventos que llegan desde husos distintos?**

Una hora local sin zona no basta para decidir qué evento ocurrió primero. Exige un desplazamiento UTC en la entrada, interpreta el texto y convierte el instante a una zona común. El cambio puede desplazar la fecha al día anterior.

## Predice la salida

Como `OffsetDateTime` en Java, un `datetime` con desplazamiento representa un instante. Observa cómo Python imprime la zona indicada mediante Z.

```python
from datetime import datetime

print(datetime.fromisoformat("2025-01-01T10:00:00Z"))
```

<details>
<summary>Comprobar predicción</summary>

```text
2025-01-01 10:00:00+00:00
```

</details>

## Ejemplo paso a paso

```python
from datetime import UTC, datetime

origen = datetime.fromisoformat("2025-01-02T00:30:00+02:00")
convertido = origen.astimezone(UTC)
etiquetado = origen.replace(tzinfo=UTC)
print(convertido.isoformat())
print(origen == convertido, origen == etiquetado)
```

El programa imprime

```text
2025-01-01T22:30:00+00:00
True False
```

Convertir resta dos horas al reloj y conserva el instante. Reetiquetar conserva la hora visible y cambia el instante. Para una zona geográfica con cambios estacionales, usa `zoneinfo.ZoneInfo` con el nombre de la región y una base de zonas disponible.

## Reto del día

Convierte una fecha ISO con zona a UTC usando isoformat. Rechaza fechas sin zona con ValueError.

Abre [retos/d16.py](../../retos/d16.py) y completa esta definición.

```python
def en_utc(texto): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d16 import en_utc

print(en_utc("2025-01-02T00:30:00+02:00"))
```

```text
2025-01-01T22:30:00+00:00
```

<details>
<summary>Necesito una pista</summary>

Para los objetos que devuelve `fromisoformat`, comprueba `tzinfo is None` antes de llamar a `astimezone`. De lo contrario dependerías de la zona local.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 16
```

[Leer los casos de prueba](../../pruebas/d16.py) · [Comparar con la solución](../../soluciones/d16.py)

## Repaso sin mirar el código

¿Representan el mismo instante `10:00+02:00` y `08:00Z` en la misma fecha?

<details>
<summary>Ver respuesta</summary>

Sí. Z indica UTC y el primer reloj lleva dos horas de adelanto.

</details>

**Para ir más lejos.** Ordena tres eventos con desplazamientos diferentes antes y después de convertirlos a UTC. Compara con ordenar el texto original.

[Documentación de Python](https://docs.python.org/es/3/library/datetime.html#datetime.datetime.astimezone)

---

[15 · Errores de tipo](../15_errores_de_tipo/README.md) · [Temario](../../README.md#temario) · [17 · Manejo de excepciones](../17_manejo_de_excepciones/README.md)

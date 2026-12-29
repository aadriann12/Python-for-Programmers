[27 · Python con MongoDB](../27_python_con_mongodb/README.md) · [Temario](../../README.md#temario) · [29 · Creación de APIs](../29_creacion_de_apis/README.md)

# 28 · Consumo de APIs

**Peticiones, estados HTTP y JSON**

Un cliente envía GET para leer un recurso. Comprueba el estado antes de interpretar el cuerpo. Un 200 puede incluir JSON, un 204 carece de cuerpo y un 404 indica ausencia. Separa transporte y decodificación para probar sin depender de un servidor.

## Predice la salida

```python
import json
from urllib.request import Request

request = Request("https://example.org/items", headers={"Accept": "application/json"})
print(request.get_method(), json.loads('{"items":[1,2]}'))
```

<details>
<summary>Comprobar predicción</summary>

```text
GET {'items': [1, 2]}
```

</details>

## Reto del día

Devuelve el JSON decodificado para 200, None para 204 y lanza ValueError para otros estados.

[retos/d28.py](../../retos/d28.py)

```python
def decode(status, body): ...
```

<details>
<summary>Necesito una pista</summary>

Decide por estado antes de llamar a json.loads.

</details>

```bash
python3 estudiar.py 28
```

[Pruebas](../../pruebas/d28.py) · [Solución](../../soluciones/d28.py)

## Repaso

¿Se envía una petición al construir Request?

<details>
<summary>Respuesta</summary>

No. El ejemplo analiza una respuesta local. Para una petición real usa urlopen con un tiempo límite y gestiona HTTPError.

</details>

**Ampliación** · [35 · JSON y patrones](../35_json_y_patrones/README.md)

---

[27 · Python con MongoDB](../27_python_con_mongodb/README.md) · [Temario](../../README.md#temario) · [29 · Creación de APIs](../29_creacion_de_apis/README.md)

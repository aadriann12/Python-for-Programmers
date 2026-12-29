[28 · Consumo de APIs](../28_consumo_de_apis/README.md) · [Temario](../../README.md#temario) · [30 · Conclusiones y proyecto final](../30_conclusiones_y_proyecto_final/README.md)

# 29 · Creación de APIs

**Endpoints, métodos y respuestas**

Define primero el contrato. GET /status devuelve un objeto JSON con estado 200. Las rutas desconocidas devuelven 404 y los métodos no admitidos en una ruta conocida devuelven 405. WSGI permite conectar la lógica a un servidor local.

## Predice la salida

```python
import json
from http import HTTPStatus

print(HTTPStatus(200).phrase, json.dumps({"ok": True}))
```

<details>
<summary>Comprobar predicción</summary>

```text
OK {"ok": true}
```

</details>

## Reto del día

Devuelve una pareja de estado y diccionario. GET /status responde 200 y {"ok": True}. Para ruta desconocida usa 404 y para método incorrecto usa 405, ambos con diccionario vacío.

[retos/d29.py](../../retos/d29.py)

```python
def route(method, path): ...
```

<details>
<summary>Necesito una pista</summary>

Comprueba primero la ruta y después el método.

</details>

```bash
python3 estudiar.py 29
```

[Pruebas](../../pruebas/d29.py) · [Solución](../../soluciones/d29.py)

## Repaso

¿Por qué devolver un diccionario antes de serializar?

<details>
<summary>Respuesta</summary>

La lógica se prueba sin red. El adaptador HTTP decide cómo codificar la respuesta y qué cabeceras enviar.

</details>

[Servidor local](server.py) · Desde la raíz del curso ejecuta `python3 dias/29_creacion_de_apis/server.py` y abre http://127.0.0.1:8080/status. Por defecto usa la solución. Añade `--practica` para ejecutar tu código. Detén el servidor con Ctrl+C.

**Ampliación** · [38 · Concurrencia asíncrona](../38_concurrencia_asincrona/README.md)

---

[28 · Consumo de APIs](../28_consumo_de_apis/README.md) · [Temario](../../README.md#temario) · [30 · Conclusiones y proyecto final](../30_conclusiones_y_proyecto_final/README.md)

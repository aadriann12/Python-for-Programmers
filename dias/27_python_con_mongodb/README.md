[26 · Desarrollo web con Python](../26_desarrollo_web_con_python/README.md) · [Temario](../../README.md#temario) · [28 · Consumo de APIs](../28_consumo_de_apis/README.md)

# 27 · Python con MongoDB

**Documentos, colecciones y consultas**

MongoDB agrupa documentos en colecciones. PyMongo representa un documento como un diccionario. `find` recibe un filtro y una proyección, y devuelve un cursor. Practicarás con una colección simulada. Para probar con una base propia instala `python -m pip install pymongo` y usa una colección de prueba.

## Predice la salida

```python
from unittest.mock import Mock

collection = Mock()
collection.find.return_value = iter([{"name": "Ada"}])
rows = collection.find({"active": True}, {"name": 1, "_id": 0})
print(list(rows))
```

<details>
<summary>Comprobar predicción</summary>

```text
[{'name': 'Ada'}]
```

</details>

## Reto del día

Consulta los documentos con active igual a True. Proyecta solo name, excluye _id y devuelve la lista de nombres en el orden recibido.

[retos/d27.py](../../retos/d27.py)

```python
def active(collection): ...
```

<details>
<summary>Necesito una pista</summary>

Usa collection.find con dos diccionarios y recorre el cursor una vez.

</details>

```bash
python3 estudiar.py 27
```

[Pruebas](../../pruebas/d27.py) · [Solución](../../soluciones/d27.py)

## Repaso

¿Qué valida el doble de prueba?

<details>
<summary>Respuesta</summary>

La consulta enviada y el tratamiento del cursor. Para comprobar el servidor necesitas una prueba de integración con MongoDB.

</details>

**Ampliación** · [36 · SQLite y parámetros](../36_sqlite_y_parametros/README.md)

## Integración local opcional

Con MongoDB en ejecución y PyMongo instalado, pasa una colección existente a la misma función. La consulta solo lee datos.

```python
from pymongo import MongoClient
from retos.d27 import active

with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000) as client:
    print(active(client["course"]["users"]))
```

---

[26 · Desarrollo web con Python](../26_desarrollo_web_con_python/README.md) · [Temario](../../README.md#temario) · [28 · Consumo de APIs](../28_consumo_de_apis/README.md)

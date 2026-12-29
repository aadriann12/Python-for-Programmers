[32 · Objetos y protocolos](../32_objetos_y_protocolos/README.md) · [Temario](../../README.md#temario) · [34 · CSV y dinero](../34_csv_y_dinero/README.md)

# 33 · Agrupar datos

**¿Cómo agrupar eventos y resolver empates?**

Cuando la pregunta es cuántas veces aparece cada valor, `Counter` evita inicializar y actualizar manualmente un diccionario. Consume la fuente una vez y conserva un contador por valor distinto. Los elementos deben poder usarse como claves.

## Predice la salida

Compara este recuento con `array_count_values` de PHP. ¿Qué dos letras quedarían en los primeros puestos?

```python
from collections import Counter

print(Counter("banana").most_common(2))
```

<details>
<summary>Comprobar predicción</summary>

```text
[('a', 3), ('n', 2)]
```

</details>

## Ejemplo paso a paso

```python
from collections import Counter

conteo = Counter(iter(["sur", "norte", "norte", "sur"]))
print(conteo["este"])
print(conteo.most_common(2))
print(Counter().most_common(1))
```

El programa imprime

```text
0
[('sur', 2), ('norte', 2)]
[]
```

En el empate gana sur porque fue el primer valor observado. Con una fuente vacía, `most_common(1)` devuelve una lista vacía. La posición cero de la primera pareja contiene el elemento y la segunda su frecuencia.

## Reto del día

Devuelve el evento más frecuente o None para entrada vacía. En empate gana el primero que apareció.

Abre [retos/d33.py](../../retos/d33.py) y completa esta definición.

```python
def frecuente(eventos): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d33 import frecuente

print(frecuente(["norte", "sur", "sur", "norte"]))
```

```text
norte
```

<details>
<summary>Necesito una pista</summary>

Evita acceder a la primera pareja antes de comprobar que existe. El resultado que buscas es el elemento.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 33
```

[Leer los casos de prueba](../../pruebas/d33.py) · [Comparar con la solución](../../soluciones/d33.py)

## Repaso sin mirar el código

¿Se puede decidir si un generador está vacío con `if eventos`?

<details>
<summary>Ver respuesta</summary>

Un generador agotado sigue siendo un objeto verdadero. Comprueba el resultado de consumirlo o pide el siguiente elemento con una marca de fin.

</details>

**Para ir más lejos.** Genera un informe con los tres eventos más frecuentes y sus porcentajes. Trata de forma explícita la entrada vacía.

[Documentación de Python](https://docs.python.org/es/3/library/collections.html#collections.Counter)

---

[32 · Objetos y protocolos](../32_objetos_y_protocolos/README.md) · [Temario](../../README.md#temario) · [34 · CSV y dinero](../34_csv_y_dinero/README.md)

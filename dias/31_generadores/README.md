[Temario](../../README.md#temario) · [32 · Objetos y protocolos](../32_objetos_y_protocolos/README.md)

# 31 · Generadores

**¿Cómo procesar un flujo sin conocer su tamaño?**

Una función con `yield` produce un generador al llamarla. Cada petición de un elemento reanuda el código donde se suspendió. Así puedes calcular solo lo que el consumidor necesita. Si un filtro descarta todos los datos de una fuente infinita, pedir un elemento puede no terminar.

## Predice la salida

Si conoces los generadores de PHP o JavaScript, identifica qué llamada consume el primer elemento y cuál agota los demás.

```python
g = (x * x for x in range(3))
print(next(g), list(g), list(g))
```

<details>
<summary>Comprobar predicción</summary>

```text
0 [1, 4] []
```

</details>

## Ejemplo paso a paso

```python
from itertools import count, islice


def pares():
    for n in count():
        if n % 2 == 0:
            yield n


flujo = pares()
print(list(islice(flujo, 3)))
print(next(flujo))
```

El programa imprime

```text
[0, 2, 4]
6
```

`count()` genera enteros sin fin. `islice` solicita tres resultados y deja el generador listo para continuar. `list(flujo)` intentaría agotar una fuente infinita. El consumo de memoria depende del estado que decidas conservar entre dos pausas.

## Reto del día

Genera solo los números mayores que cero bajo demanda. La entrada puede ser infinita.

Abre [retos/d31.py](../../retos/d31.py) y completa esta definición.

```python
def positivos(numeros): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d31 import positivos

print(list(positivos([-3, 0, 5, 2])))
```

```text
[5, 2]
```

<details>
<summary>Necesito una pista</summary>

Recorre la entrada directamente y emite cada resultado con `yield` en cuanto cumpla la condición.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 31
```

[Leer los casos de prueba](../../pruebas/d31.py) · [Comparar con la solución](../../soluciones/d31.py)



## Repaso sin mirar el código

¿Cuándo se propaga un error de conversión situado después del primer `yield`?

<details>
<summary>Ver respuesta</summary>

Cuando vuelves a pedir datos y la ejecución alcanza la conversión. Crear el generador no ejecuta su cuerpo.

</details>

**Para ir más lejos.** Encadena un filtro, una transformación y un límite de cinco elementos usando generadores.

[Documentación de Python](https://docs.python.org/es/3/tutorial/classes.html#generators)

---

[Temario](../../README.md#temario) · [32 · Objetos y protocolos](../32_objetos_y_protocolos/README.md)

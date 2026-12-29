[31 · Generadores](../31_generadores/README.md) · [Temario](../../README.md#temario) · [33 · Agrupar datos](../33_agrupar_datos/README.md)

# 32 · Objetos y protocolos

**¿Qué hace que un objeto funcione en un bucle?**

Un protocolo describe operaciones que un objeto ofrece. Para empezar una iteración, `iter(objeto)` puede llamar a `objeto.__iter__()`. El resultado debe ser un iterador que responda a `next`. Si cada recorrido necesita empezar desde cero, devuelve un iterador nuevo cada vez.

## Predice la salida

En Java implementarías `Iterable`. Aquí `iter` solicita un iterador al objeto y `list` consume sus valores.

```python
print(list(iter(range(3))))
```

<details>
<summary>Comprobar predicción</summary>

```text
[0, 1, 2]
```

</details>

## Ejemplo paso a paso

```python
class Colores:
    def __init__(self, valores):
        self.valores = tuple(valores)

    def __iter__(self):
        return iter(self.valores)


paleta = Colores(iter(["rojo", "azul"]))
a, b = iter(paleta), iter(paleta)
print(next(a), next(a), next(b))
```

El programa imprime

```text
rojo azul rojo
```

Los cursores avanzan de forma independiente. La tupla permite recorrer de nuevo una fuente que solo entregaba sus valores una vez. Pagas ese beneficio con memoria proporcional al número de elementos. Esta estrategia exige una entrada finita.

## Reto del día

Construye Lote(datos) guardando una instantánea en una tupla. Permite dos recorridos aunque datos sea un iterador.

Abre [retos/d32.py](../../retos/d32.py) y completa esta definición.

```python
class Lote: ...
```

Uso esperado una vez implementado el reto

```python
from retos.d32 import Lote

print(list(Lote(iter([1, 2]))))
```

```text
[1, 2]
```

<details>
<summary>Necesito una pista</summary>

En `__init__` materializa una vez. En `__iter__` crea el cursor a partir de lo que ya guardaste.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 32
```

[Leer los casos de prueba](../../pruebas/d32.py) · [Comparar con la solución](../../soluciones/d32.py)

## Repaso sin mirar el código

¿Qué pasaría si devolvieras siempre el mismo iterador guardado en un atributo?

<details>
<summary>Ver respuesta</summary>

El segundo recorrido continuaría donde terminó el primero. Si se agotó, no devolvería elementos.

</details>

**Para ir más lejos.** Implementa `__len__` y comprueba cómo cambia `bool` para un lote vacío.

[Documentación de Python](https://docs.python.org/es/3/tutorial/classes.html#iterators)

---

[31 · Generadores](../31_generadores/README.md) · [Temario](../../README.md#temario) · [33 · Agrupar datos](../33_agrupar_datos/README.md)

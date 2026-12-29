[10 · Bucles](../10_bucles/README.md) · [Temario](../../README.md#temario) · [12 · Módulos](../12_modulos/README.md)

# 11 · Funciones

**Parámetros, retorno y argumentos opcionales**

`def` crea una función y `return` entrega un resultado. Sin retorno explícito se obtiene None. Distingue parámetros posicionales y nombrados. `*args` recoge posiciones adicionales y `**kwargs` recoge argumentos nombrados.

## Práctica · Argumentos mutables

**¿Por qué recuerda una función llamadas anteriores?**

Cuando Python ejecuta `def`, crea la función y guarda sus valores predeterminados. Si uno de ellos es una lista, cada llamada que omita el argumento recibirá esa misma lista. En un servicio esto podría mezclar los mensajes de dos peticiones. Crea el contenedor dentro de la función en el caso en que falte.

## Predice la salida

Los argumentos predeterminados en JavaScript se calculan al llamar. Sigue la misma lista a través de estas dos llamadas de Python.

```python
def guardar(x, xs=[]):
    xs.append(x)
    return xs


print(guardar(1))
print(guardar(2))
```

<details>
<summary>Comprobar predicción</summary>

```text
[1]
[1, 2]
```

</details>

## Ejemplo paso a paso

```python
def registrar(texto, *, destino=None):
    if destino is None:
        destino = []
    destino.append(texto)
    return destino


buzon = []
print(registrar("A"), registrar("B"))
print(registrar("C", destino=buzon) is buzon)
```

El programa imprime

```text
['A'] ['B']
True
```

El asterisco solo delante de `destino` obliga a escribir su nombre en la llamada. Con `destino or []` perderías la lista vacía aportada por quien llama. Con `return destino.append(texto)` devolverías `None`.

## Reto del día

Añade x y devuelve el mismo historial si lo recibes, incluso vacío. Aísla las llamadas sin historial.

Abre [retos/d11.py](../../retos/d11.py) y completa esta definición.

```python
def anotar(x, *, historial=None): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d11 import anotar

print(anotar("fin", historial=["inicio"]))
```

```text
['inicio', 'fin']
```

<details>
<summary>Necesito una pista</summary>

Decide primero si debes crear el historial. Después añade el elemento y devuelve la referencia que acabas de modificar.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 11
```

[Leer los casos de prueba](../../pruebas/d11.py) · [Comparar con la solución](../../soluciones/d11.py)

## Repaso sin mirar el código

¿Una tupla predeterminada que contiene una lista sería segura frente a mutaciones?

<details>
<summary>Ver respuesta</summary>

La tupla conserva las referencias, pero la lista que contiene sigue siendo mutable. Sus cambios también se compartirían entre llamadas.

</details>

**Para ir más lejos.** Comprueba que dos historiales explícitos pueden crecer en paralelo sin mezclar entradas.

[Documentación de Python](https://docs.python.org/es/3/tutorial/controlflow.html#default-argument-values)

---

[10 · Bucles](../10_bucles/README.md) · [Temario](../../README.md#temario) · [12 · Módulos](../12_modulos/README.md)

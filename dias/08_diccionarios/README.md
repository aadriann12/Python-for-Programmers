[07 · Conjuntos](../07_conjuntos/README.md) · [Temario](../../README.md#temario) · [09 · Condicionales](../09_condicionales/README.md)

# 08 · Diccionarios

**Claves, valores y acceso seguro**

Un diccionario asocia claves únicas a valores y conserva el orden de inserción. `d[k] = v` actualiza un dato. `for k, v in d.items():` recorre las parejas. `k in d` busca entre las claves.

## Práctica · Diccionarios y ausencia

**¿Cómo distinguir una clave ausente de un valor explícito?**

Una preferencia puede estar sin definir, desactivada con `None` o configurada con un texto. El acceso directo `perfil["idioma"]` es útil si una ausencia indica un error de contrato. Con `get` puedes definir una alternativa para el caso ausente sin cambiar el diccionario.

## Predice la salida

Compara `dict.get` con `getOrDefault` de Java y con el operador `??` de PHP. ¿Qué sucede cuando la clave existe con valor nulo?

```python
print({"x": None}.get("x", 5), {}.get("x", 5))
```

<details>
<summary>Comprobar predicción</summary>

```text
None 5
```

</details>

## Ejemplo paso a paso

```python
ausente = object()
for perfil in ({}, {"idioma": None}, {"idioma": "ca"}):
    valor = perfil.get("idioma", ausente)
    print("heredar" if valor is ausente else valor)
```

El programa imprime

```text
heredar
None
ca
```

El objeto nuevo sirve como marca única. Solo hace falta si quieres detectar la ausencia y procesarla aparte. Para un valor alternativo fijo basta con pasarlo como segundo argumento de `get`. Ese argumento se evalúa siempre, aunque la clave exista.

## Reto del día

Lee la clave lang con alternativa "es" solo cuando falta.

Abre [retos/d08.py](../../retos/d08.py) y completa esta definición.

```python
def idioma(perfil): ...
```

Uso esperado una vez implementado el reto

```python
from retos.d08 import idioma

print(idioma({"lang": None}))
```

```text
None
```

<details>
<summary>Necesito una pista</summary>

La clave del ejercicio se llama `"lang"`. Comprueba qué sucede si contiene la cadena vacía.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 8
```

[Leer los casos de prueba](../../pruebas/d08.py) · [Comparar con la solución](../../soluciones/d08.py)

## Repaso sin mirar el código

¿En qué caso `perfil.get("lang") or "es"` cambiaría una preferencia explícita?

<details>
<summary>Ver respuesta</summary>

Cuando el valor sea `None` o una cadena vacía, entre otros valores falsos. La clave puede estar presente en ambos casos.

</details>

**Para ir más lejos.** Combina preferencias de usuario, equipo y sistema. Detén la búsqueda en la primera clave presente, aunque valga `None`.

[Documentación de Python](https://docs.python.org/es/3/library/stdtypes.html#dict.get)

---

[07 · Conjuntos](../07_conjuntos/README.md) · [Temario](../../README.md#temario) · [09 · Condicionales](../09_condicionales/README.md)

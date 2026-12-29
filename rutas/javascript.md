[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De JavaScript a Python

## Ausencia y asincronía

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**JavaScript**

```javascript
const intentos = 0;
console.log(intentos ?? 3, intentos || 3);
```

**Python**

```python
intentos = 0
print(3 if intentos is None else intentos, intentos or 3)
```

<details>
<summary>Comparar resultados</summary>

Ambos imprimen `0 3`. En una traducción de `??` usa una prueba explícita de ausencia. Si recibes un diccionario, decide si quieres tratar por separado una clave ausente y una que contiene `None`.

</details>

## Dos hábitos que conviene revisar

- Los arrays vacíos de JS son verdaderos. En Python una lista vacía es falsa. Para saber si hay elementos, `if filas:` cumple el papel de `if (filas.length > 0)`.
- Una función `async` de JS empieza a ejecutar su cuerpo al llamarla. Una `async def` de Python produce una corrutina que debes esperar o programar. Cambia `await Promise.all(...)` por `await asyncio.gather(*tareas)` en el caso simple.

## Tus primeras cinco lecciones

1. [02 · El cero que desaparece](../dias/02_variables_y_funciones_integradas/README.md)
1. [08 · Diccionarios y ausencia](../dias/08_diccionarios/README.md)
1. [11 · Argumentos mutables](../dias/11_funciones/README.md)
1. [13 · Comprensiones](../dias/13_comprension_de_listas/README.md)
1. [38 · Concurrencia asíncrona](../dias/38_concurrencia_asincrona/README.md)

**Prueba de transferencia.** Reescribe una cadena `filter`, `map` y `find` con `next` sobre un generador. Usa una entrada sin coincidencias para elegir el valor alternativo.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Swift a Python

## Semántica de valor y opcionales

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Swift**

```swift
var a = [1, 2]
var b = a
b.append(3)
print(a.count, b.count)
```

**Python**

```python
a = [1, 2]
b = a
b.append(3)
print(len(a), len(b))
```

<details>
<summary>Comparar resultados</summary>

El array de Swift tiene semántica de valor e imprime `2 3`. En Python ambos nombres ven la misma lista e imprimen `3 3`. Usa `list(a)` para crear un contenedor exterior independiente.

</details>

## Dos hábitos que conviene revisar

- Elige explícitamente cuándo reemplazar `None` para conservar el comportamiento de `??`. Las anotaciones de Python no obligan a desenvolver el valor antes de llamar a un método.
- El equivalente de un `compactMap` puede ser un generador de conversiones seguido de una comprensión que filtre `None`. Comprueba que conserve los ceros válidos y ejecute la conversión una sola vez.

## Tus primeras cinco lecciones

1. [01 · Valores e identidad](../dias/01_introduccion_a_python/README.md)
1. [02 · El cero que desaparece](../dias/02_variables_y_funciones_integradas/README.md)
1. [05 · Listas compartidas](../dias/05_listas/README.md)
1. [13 · Comprensiones](../dias/13_comprension_de_listas/README.md)
1. [17 · Excepciones precisas](../dias/17_manejo_de_excepciones/README.md)

**Prueba de transferencia.** Convierte una secuencia de cadenas en enteros descartando solo las conversiones fallidas. Incluye la cadena cero y una cadena vacía.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

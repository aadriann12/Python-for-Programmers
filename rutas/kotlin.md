[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Kotlin a Python

## Nulabilidad y valores por defecto

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Kotlin**

```kotlin
fun main() {
    val limite: Int? = 0
    println(limite ?: 20)
}
```

**Python**

```python
limite = 0
print(20 if limite is None else limite)
```

<details>
<summary>Comparar resultados</summary>

El valor sigue siendo cero. El operador Elvis selecciona el valor alternativo si la izquierda es nula. Usar `or` en Python también reemplazaría un cero legítimo.

</details>

## Dos hábitos que conviene revisar

- Una referencia `val` puede apuntar a una colección mutable. En Python asignar otro nombre a una lista comparte esa lista y, además, el nombre se puede reasignar.
- Una data class tiene puntos en común con `@dataclass`. Usa `dataclasses.replace` para construir una versión con campos actualizados. La inmutabilidad de los campos no congela los objetos que contienen.

## Tus primeras cinco lecciones

1. [02 · El cero que desaparece](../dias/02_variables_y_funciones_integradas/README.md)
1. [05 · Listas compartidas](../dias/05_listas/README.md)
1. [11 · Argumentos mutables](../dias/11_funciones/README.md)
1. [15 · Tipos en ejecución](../dias/15_errores_de_tipo/README.md)
1. [21 · Clases de datos](../dias/21_clases_y_objetos/README.md)

**Prueba de transferencia.** Modela un producto con nombre y precio. Genera una copia con otro precio y verifica que el primer producto no cambió.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

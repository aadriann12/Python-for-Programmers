[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Java a Python

## Streams y modelos de datos

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Java**

```java
var ids = java.util.List.of(3, -1, 5);
var dobles = ids.stream().filter(x -> x > 0).map(x -> 2 * x).toList();
System.out.println(dobles);
```

**Python**

```python
ids = [3, -1, 5]
dobles = [2 * x for x in ids if x > 0]
print(dobles)
```

<details>
<summary>Comparar resultados</summary>

El fragmento para JShell de Java 17 y el código Python producen `[6, 10]`. La comprensión construye una lista modificable. `Stream.toList()` devuelve una lista no modificable.

</details>

## Dos hábitos que conviene revisar

- La igualdad por contenido que aplicarías con `equals` suele corresponder a `==`. En Python una clase propia hereda comparación por identidad de object si no implementa igualdad por valor.
- Si una clase solo contiene funciones estáticas, prueba un módulo. Para un record, estudia `@dataclass(frozen=True)`. Para `try-with-resources`, busca un gestor de contexto con `with`.

## Tus primeras cinco lecciones

1. [01 · Valores e identidad](../dias/01_introduccion_a_python/README.md)
1. [12 · Módulos y rutas](../dias/12_modulos/README.md)
1. [13 · Comprensiones](../dias/13_comprension_de_listas/README.md)
1. [19 · Archivos y recursos](../dias/19_manejo_de_archivos/README.md)
1. [21 · Clases de datos](../dias/21_clases_y_objetos/README.md)

**Prueba de transferencia.** Convierte la lista de dobles en una suma sin materializar resultados intermedios. Usa `sum` con un generador y prueba una entrada vacía.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

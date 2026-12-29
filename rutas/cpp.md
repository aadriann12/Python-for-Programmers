[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De C++ a Python

## Copias y referencias

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**C++**

```cpp
#include <iostream>
#include <vector>
int main() {
    std::vector<int> a{1};
    auto b = a;
    b.push_back(2);
    std::cout << a.size();
}
```

**Python**

```python
a = [1]
b = a
b.append(2)
print(len(a))
```

<details>
<summary>Comparar resultados</summary>

El vector original de C++ mantiene tamaño 1. La lista de Python pasa a tamaño 2. Para copiar el contenedor exterior usa `a.copy()`. Si hay elementos mutables dentro, inspecciona cuáles deben permanecer compartidos.

</details>

## Dos hábitos que conviene revisar

- El cierre determinista de recursos que obtienes con RAII se expresa a menudo con `with`. Evita confiar en el momento en que se ejecuta `__del__` para cerrar un archivo.
- Un algoritmo genérico que espera un rango se puede traducir a una función que acepta un iterable. Si solo necesitas una pasada, evita pedir longitud o posiciones y acepta también generadores.

## Tus primeras cinco lecciones

1. [01 · Valores e identidad](../dias/01_introduccion_a_python/README.md)
1. [05 · Listas compartidas](../dias/05_listas/README.md)
1. [19 · Archivos y recursos](../dias/19_manejo_de_archivos/README.md)
1. [31 · Generadores](../dias/31_generadores/README.md)
1. [32 · Objetos y protocolos](../dias/32_objetos_y_protocolos/README.md)

**Prueba de transferencia.** Compara `copy.copy` y `copy.deepcopy` sobre una lista de listas. Modifica un elemento interior y explica qué se comparte.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

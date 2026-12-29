[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De C# a Python

## LINQ y evaluación diferida

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**C#**

```csharp
using System;
using System.Linq;
var xs = new[] {2, 4};
var consulta = xs.Select(n => n * 2);
Console.WriteLine(consulta.Sum());
Console.WriteLine(consulta.Sum());
```

**Python**

```python
xs = [2, 4]
consulta = (n * 2 for n in xs)
print(sum(consulta))
print(sum(consulta))
```

<details>
<summary>Comparar resultados</summary>

Aquí LINQ recorre el array dos veces y devuelve 12 en ambos casos. El generador de Python imprime 12 y después 0. Se consumió en la primera suma. Guarda una lista si necesitas repetir el recorrido.

</details>

## Dos hábitos que conviene revisar

- El operador `??` se corresponde con una decisión explícita sobre `None`. Para ordenar por dos criterios como `OrderBy` y `ThenBy` pasa una clave de tupla a `sorted`.
- Un `using` que garantiza la liberación de recursos tiene su paralelo en `with` si el objeto implementa el protocolo de contexto. Una propiedad calculada de C# se puede expresar con `|property`.

## Tus primeras cinco lecciones

1. [14 · Ordenación estable](../dias/14.md)
1. [19 · Archivos y recursos](../dias/19.md)
1. [20 · Generadores](../dias/20.md)
1. [21 · Clases de datos](../dias/21.md)
1. [29 · Concurrencia asíncrona](../dias/29.md)

**Prueba de transferencia.** Repite la suma dos veces sin guardar la lista de dobles. Define una función que cree un generador nuevo en cada llamada.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

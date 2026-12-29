[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De TypeScript a Python

## Anotar y validar datos externos

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**TypeScript**

```typescript
type Usuario = { nombre: string };
const saludo = (u: Usuario): string => u.nombre.toUpperCase();
console.log(saludo({ nombre: "Ada" }));
```

**Python**

```python
from typing import TypedDict


class Usuario(TypedDict):
    nombre: str


def saludo(u: Usuario) -> str:
    return u["nombre"].upper()


print(saludo({"nombre": "Ada"}))
```

<details>
<summary>Comparar resultados</summary>

Ambos producen `ADA`. Un `TypedDict` documenta las claves para herramientas de tipos. En ejecución, el valor sigue siendo un diccionario y la clave ausente provocaría `KeyError`.

</details>

## Dos hábitos que conviene revisar

- Una clave `nombre?: string` se aproxima a `NotRequired[str]` en un TypedDict. Una clave obligatoria que permite valor nulo se expresa como `str | None`. Separa el contrato de presencia del de contenido.
- El estrechamiento de tipos por `typeof` tiene un paralelo en `isinstance`. Para un dato JSON, combina patrones de diccionario con guardas y conserva un caso que rechace entradas inesperadas.

## Tus primeras cinco lecciones

1. [08 · Diccionarios y ausencia](../dias/08_diccionarios/README.md)
1. [15 · Tipos en ejecución](../dias/15_errores_de_tipo/README.md)
1. [21 · Clases de datos](../dias/21_clases_y_objetos/README.md)
1. [35 · JSON y patrones](../dias/35_json_y_patrones/README.md)
1. [38 · Concurrencia asíncrona](../dias/38_concurrencia_asincrona/README.md)

**Prueba de transferencia.** Añade un alias opcional y otro campo obligatorio que pueda ser nulo. Prueba los dos tipos de ausencia sin usar un analizador estático.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

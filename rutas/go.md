[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Go a Python

## Presencia en mapas y manejo de errores

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Go**

```go
package main
import "fmt"
func main() {
    m := map[string]int{"x": 0}
    valor, ok := m["y"]
    fmt.Println(valor, ok)
}
```

**Python**

```python
m = {"x": 0}
print(m.get("y", 0), "y" in m)
```

<details>
<summary>Comparar resultados</summary>

En ambos casos verás cero y falso. El acceso directo `m["y"]` en Python lanzaría `KeyError`. Para distinguir una ausencia de un número cero explícito usa `in` o un objeto centinela.

</details>

## Dos hábitos que conviene revisar

- Una devolución de varios valores se expresa mediante tupla y desempaquetado. Para fallos excepcionales de conversión se suele propagar `ValueError` hasta una capa que pueda decidir qué hacer.
- El planificador de `asyncio` necesita puntos de suspensión cooperativos. No traduzcas una goroutine intensiva en CPU a una corrutina esperando que libere el bucle automáticamente.

## Tus primeras cinco lecciones

1. [06 · Desempaquetado](../dias/06_tuplas/README.md)
1. [08 · Diccionarios y ausencia](../dias/08_diccionarios/README.md)
1. [17 · Excepciones precisas](../dias/17_manejo_de_excepciones/README.md)
1. [32 · Objetos y protocolos](../dias/32_objetos_y_protocolos/README.md)
1. [38 · Concurrencia asíncrona](../dias/38_concurrencia_asincrona/README.md)

**Prueba de transferencia.** Escribe una función que lea una clave y devuelva una pareja valor y presencia. Prueba con cero, ausencia y None.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Rust a Python

## Propiedad y consumo de iteradores

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Rust**

```rust
fn main() {
    let xs = vec![2, 3];
    let dobles: Vec<_> = xs.iter().map(|x| *x * 2).collect();
    println!("{:?} {:?}", xs, dobles);
}
```

**Python**

```python
xs = [2, 3]
dobles = [x * 2 for x in xs]
print(xs, dobles)
```

<details>
<summary>Comparar resultados</summary>

Ambos conservan la entrada y construyen `[4, 6]`. En Rust el ejemplo toma prestados los elementos. Python no impone reglas de préstamo. Varias referencias pueden modificar la misma colección.

</details>

## Dos hábitos que conviene revisar

- Al traducir `Option<T>` suele bastar un valor que admita `None`. Si `None` también es un dato válido necesitarás otra marca. `match` de Python no exige cubrir todos los casos.
- En Rust muchas operaciones terminales toman el iterador por valor. En Python el objeto generador sigue accesible después de agotarse, aunque ya no produzca elementos.

## Tus primeras cinco lecciones

1. [05 · Listas compartidas](../dias/05_listas/README.md)
1. [08 · Diccionarios y ausencia](../dias/08_diccionarios/README.md)
1. [31 · Generadores](../dias/31_generadores/README.md)
1. [32 · Objetos y protocolos](../dias/32_objetos_y_protocolos/README.md)
1. [35 · JSON y patrones](../dias/35_json_y_patrones/README.md)

**Prueba de transferencia.** Prueba el mismo consumidor con una lista y con `iter(lista)`. Repite la operación y compara qué parte de la entrada se mantiene disponible.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

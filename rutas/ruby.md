[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De Ruby a Python

## Verdad y transformación de listas

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**Ruby**

```ruby
valores = [0, "", [], nil, false, 2]
p valores.select { |x| x }
```

**Python**

```python
valores = [0, "", [], None, False, 2]
print([x for x in valores if x])
```

<details>
<summary>Comparar resultados</summary>

En Ruby se conservan el cero, la cadena vacía, el array vacío y el dos. En Python solo queda el dos. Define la política de filtrado antes de traducir bloques con `select`.

</details>

## Dos hábitos que conviene revisar

- Para omitir únicamente valores nulos, usa `if x is not None`. La prueba `x != False` eliminaría también el cero porque `0 == False`.
- En Ruby `yield` invoca el bloque proporcionado por quien llama. En Python suspende una función generadora y ofrece un valor al consumidor. Para recibir un callback pasa una función como argumento.

## Tus primeras cinco lecciones

1. [02 · El cero que desaparece](../dias/02_variables_y_funciones_integradas/README.md)
1. [13 · Comprensiones](../dias/13_comprension_de_listas/README.md)
1. [15 · Tipos en ejecución](../dias/15_errores_de_tipo/README.md)
1. [31 · Generadores](../dias/31_generadores/README.md)
1. [37 · Funciones y decoradores](../dias/37_funciones_y_decoradores/README.md)

**Prueba de transferencia.** Traduce `compact` sin perder ceros ni listas vacías. Después escribe un generador que realice la misma operación.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

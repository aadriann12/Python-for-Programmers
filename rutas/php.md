[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De PHP a Python

## Arrays, claves y valores nulos

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**PHP**

```php
$p = ["lang" => null];
var_dump(isset($p["lang"]), array_key_exists("lang", $p));
```

**Python**

```python
p = {"lang": None}
print(p.get("lang") is not None, "lang" in p)
```

<details>
<summary>Comparar resultados</summary>

Ambos muestran primero falso y luego verdadero. Una clave puede existir y contener un valor nulo. Para reproducir `??` en un diccionario, guarda el resultado de `get` y sustitúyelo solo si es `None`.

</details>

## Dos hábitos que conviene revisar

- El array de PHP cubre varios usos. En Python una secuencia ordenada se suele modelar con `list`, una asociación con `dict` y una colección sin duplicados con `set`. La asignación de listas comparte referencias.
- La cadena `"0"` cuenta como falsa en PHP. En Python tiene longitud uno y cuenta como verdadera. Comprueba el formato antes de convertir importes. La comparación `==` de Python no convierte `"0"` a entero.

## Tus primeras cinco lecciones

1. [02 · El cero que desaparece](../dias/02_variables_y_funciones_integradas/README.md)
1. [05 · Listas compartidas](../dias/05_listas/README.md)
1. [08 · Diccionarios y ausencia](../dias/08_diccionarios/README.md)
1. [31 · Generadores](../dias/31_generadores/README.md)
1. [36 · SQLite y parámetros](../dias/36_sqlite_y_parametros/README.md)

**Prueba de transferencia.** Migra una consulta PDO con un parámetro de texto a SQLite. Prueba un apellido que contenga una comilla.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

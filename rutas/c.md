[Inicio](../README.md) · [Todas las rutas](../README.md#elige-tu-lenguaje) · [Preparar Python](../guias/empezar.md)

# De C a Python

## División, límites y texto

Predice qué imprime cada fragmento. Puedes seguir la ruta ejecutando solo la versión de Python.

**C**

```c
#include <stdio.h>
int main(void) {
    printf("%d %d\n", -7 / 3, -7 % 3);
    return 0;
}
```

**Python**

```python
print(-7 // 3, -7 % 3)
```

<details>
<summary>Comparar resultados</summary>

En C moderno obtienes `-2 -1`. En Python, `-3 2`. En ambos casos se cumple cociente por divisor más resto igual al dividendo. El criterio de redondeo cambia y con él el signo del resto.

</details>

## Dos hábitos que conviene revisar

- En una cadena UTF-8, `strlen` cuenta bytes hasta el primer byte nulo. `len` sobre str cuenta puntos de código. Usa `len(texto.encode("utf-8"))` si tu límite está expresado en bytes.
- Los índices negativos de una lista acceden desde el final. Un índice fuera del intervalo permitido lanza `IndexError`. Los cortes, en cambio, ajustan sus extremos. Valida tus índices externos antes del acceso.

## Tus primeras cinco lecciones

1. [03 · División y resto](../dias/03_operadores/README.md)
1. [04 · Texto y cortes](../dias/04_cadenas_de_texto/README.md)
1. [09 · Comparaciones encadenadas](../dias/09_condicionales/README.md)
1. [17 · Excepciones precisas](../dias/17_manejo_de_excepciones/README.md)
1. [19 · Archivos y recursos](../dias/19_manejo_de_archivos/README.md)

**Prueba de transferencia.** Calcula el número de bytes UTF-8 y la longitud en puntos de código de una palabra con tildes. Repite con un emoji.

[Continuar con el temario completo](../README.md#temario) · [Repaso por bloques](../guias/repaso.md)

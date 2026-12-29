[Inicio](../README.md) · [Instalación](empezar.md)

# ¿Por dónde empiezo?

Intenta predecir los cinco resultados sin ejecutar el código. Anota también por qué. Si aciertas de casualidad, haz el ejercicio enlazado antes de avanzar.

## A · Referencias

```python
a = [[0]]
b = a.copy()
b[0].append(1)
print(a, a is b)
```

<details>
<summary>Resultado y ruta</summary>

`[[0, 1]] False`. Se ha copiado solo el contenedor exterior. Repasa [identidad](../dias/01_introduccion_a_python/README.md) y [listas compartidas](../dias/05_listas/README.md).

</details>

## B · Ausencia

```python
datos = {"nivel": None}
print(datos.get("nivel", 3), datos.get("nivel") or 3, bool("0"))
```

<details>
<summary>Resultado y ruta</summary>

`None 3 True`. La clave existe, el valor se considera falso y la cadena contiene un carácter. Repasa [valores falsos](../dias/02_variables_y_funciones_integradas/README.md) y [diccionarios](../dias/08_diccionarios/README.md).

</details>

## C · Llamadas

```python
def alta(x, cola=[]):
    cola.append(x)
    return len(cola)


print(alta("A"), alta("B", []), alta("C"))
```

<details>
<summary>Resultado y ruta</summary>

`1 1 2`. La primera y la tercera llamadas comparten la lista predeterminada. Repasa [argumentos mutables](../dias/11_funciones/README.md) y [decoradores](../dias/37_funciones_y_decoradores/README.md).

</details>

## D · Consumo

```python
xs = (x for x in range(4))
print(next(xs), sum(xs), list(xs))
```

<details>
<summary>Resultado y ruta</summary>

`0 6 []`. La suma agota el resto del generador. Repasa [iteración](../dias/10_bucles/README.md), [generadores](../dias/31_generadores/README.md) y [protocolos](../dias/32_objetos_y_protocolos/README.md).

</details>

## E · Validación

```python
import json

dato = json.loads("true")
print(isinstance(dato, int), type(dato) is int, dato == 1)
```

<details>
<summary>Resultado y ruta</summary>

`True False True`. Los booleanos son una subclase de entero en Python. Repasa [tipos](../dias/15_errores_de_tipo/README.md), [JSON](../dias/35_json_y_patrones/README.md) y [validación de pedidos](../dias/30_conclusiones_y_proyecto_final/README.md).

</details>

## Elige el siguiente paso

- Si las dudas aparecen en A o B, comienza por el [primer bloque](../dias/01_introduccion_a_python/README.md).
- Si te cuestan C o D, empieza por [funciones](../dias/11_funciones/README.md) y completa el [segundo taller](repaso.md#taller-2).
- Si solo te sorprende E, revisa [tipos](../dias/15_errores_de_tipo/README.md) y salta a [modelado](../dias/21_clases_y_objetos/README.md).
- Si puedes explicar los cinco resultados, intenta el [proyecto final](../dias/30_conclusiones_y_proyecto_final/README.md) sin abrir la referencia. Vuelve al [temario](../README.md#temario) para cubrir los temas que el diagnóstico deja fuera.

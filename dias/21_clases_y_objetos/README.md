[20 · Gestor de paquetes de Python](../20_gestor_de_paquetes_de_python/README.md) · [Temario](../../README.md#temario) · [22 · Extracción de datos web](../22_extraccion_de_datos_web/README.md)

# 21 · Clases y objetos

**Instancias, atributos, métodos y dataclasses**

`class` define un tipo. Al crear una instancia, `__init__` inicializa sus atributos. Los métodos reciben la instancia en `self`. Una dataclass genera parte de este código a partir de los campos declarados.

## Práctica · Clases de datos

**¿Necesitas escribir un constructor para cada modelo?**

Una clase decorada con `@dataclass` toma los campos anotados y genera el constructor y otras operaciones. Para valores derivados de los campos, una propiedad evita almacenar dos versiones del mismo dato. Python pasa la instancia al método por el primer parámetro, llamado `self` por convención.

## Predice la salida

Un `record` de Java o una `data class` de Kotlin ofrecen igualdad por valor. ¿Qué ocurre con dos objetos creados en llamadas separadas al constructor?

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Punto:
    x: int


print(Punto(1) == Punto(1))
```

<details>
<summary>Comprobar predicción</summary>

```text
True
```

</details>

## Ejemplo paso a paso

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Rectangulo:
    ancho: int
    alto: int

    @property
    def area(self) -> int:
        return self.ancho * self.alto


r = Rectangulo(3, 4)
print(r, r.area, r == Rectangulo(3, 4))
```

El programa imprime

```text
Rectangulo(ancho=3, alto=4) 12 True
```

Se lee `r.area` sin paréntesis. Python ejecuta el cálculo al acceder al atributo. Con `frozen=True` las asignaciones normales a los campos fallan. Si un campo contiene una lista, sus elementos aún se pueden modificar.

## Reto del día

Define una dataclass congelada con campos enteros precio y unidades, y propiedad total que multiplique ambos. Usa céntimos.

Abre [retos/d21.py](../../retos/d21.py) y completa esta definición.

```python
class Pedido: ...
```

Uso esperado una vez implementado el reto

```python
from retos.d21 import Pedido

print(Pedido(precio=120, unidades=3).total)
```

```text
360
```

<details>
<summary>Necesito una pista</summary>

Coloca el decorador de clase encima de `class Pedido`. La propiedad va dentro de la clase al mismo nivel que los campos.

</details>

Desde la raíz del proyecto ejecuta

```bash
python3 estudiar.py 21
```

[Leer los casos de prueba](../../pruebas/d21.py) · [Comparar con la solución](../../soluciones/d21.py)

## Repaso sin mirar el código

¿Dónde validarías que las unidades son positivas al construir el objeto?

<details>
<summary>Ver respuesta</summary>

En `__post_init__`, que llama el constructor generado después de inicializar los campos. Puedes lanzar `ValueError` si se viola una regla.

</details>

**Para ir más lejos.** Crea otro pedido con `dataclasses.replace` cambiando las unidades sin alterar el original.

[Documentación de Python](https://docs.python.org/es/3/library/dataclasses.html)


**Ampliación** · [32 · Objetos y protocolos](../32_objetos_y_protocolos/README.md)

---

[20 · Gestor de paquetes de Python](../20_gestor_de_paquetes_de_python/README.md) · [Temario](../../README.md#temario) · [22 · Extracción de datos web](../22_extraccion_de_datos_web/README.md)

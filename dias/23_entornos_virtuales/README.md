[22 · Extracción de datos web](../22_extraccion_de_datos_web/README.md) · [Temario](../../README.md#temario) · [24 · Estadística](../24_estadistica/README.md)

# 23 · Entornos virtuales

**venv, activación e intérpretes**

Crea `python3 -m venv .venv`. En macOS o Linux usa `source .venv/bin/activate` y en PowerShell `.venv\Scripts\Activate.ps1`. Ejecuta `python -m pip --version` y sal con `deactivate`. También puedes invocar directamente el ejecutable del entorno.

## Predice la salida

```python
import sys

print(sys.prefix)
print(sys.base_prefix)
print(sys.prefix != sys.base_prefix)
```

<details>
<summary>Comprobar predicción</summary>

```text
Dos rutas y True dentro de un venv o False fuera.
```

</details>

## Reto del día

Determina si Python se ejecuta en un venv a partir de los dos prefijos de sys.

[retos/d23.py](../../retos/d23.py)

```python
def in_venv(prefix, base_prefix): ...
```

<details>
<summary>Necesito una pista</summary>

Compara la ubicación activa con la instalación base.

</details>

```bash
python3 estudiar.py 23
```

[Pruebas](../../pruebas/d23.py) · [Solución](../../soluciones/d23.py)

## Repaso

¿Hace falta activar el entorno para usarlo?

<details>
<summary>Respuesta</summary>

Puedes ejecutar directamente su Python. La activación modifica el PATH de la terminal.

</details>

---

[22 · Extracción de datos web](../22_extraccion_de_datos_web/README.md) · [Temario](../../README.md#temario) · [24 · Estadística](../24_estadistica/README.md)

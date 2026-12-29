# Cómo contribuir

[Volver al curso](README.md)

Las propuestas más útiles parten de una diferencia que pueda reproducirse. Si encuentras una explicación confusa, abre una incidencia con el día, tu lenguaje de origen, lo que esperabas y lo que obtuviste. Evita incluir datos personales o credenciales.

## Añadir una ruta

1. Toma [la ruta de Go](rutas/go.md) como ejemplo. Escribe un fragmento breve en tu lenguaje y otro en Python que permita comparar los resultados.
2. Indica la versión si cambia el comportamiento. Explica dos hábitos que conviene revisar, enlaza cinco temas y propón un ejercicio de transferencia.
3. Añade el enlace a la [tabla de rutas](README.md#elige-tu-lenguaje) y comprueba los fragmentos.

## Mejorar un ejercicio

- Conserva la plantilla de `retos` sin resolver. Incluye la implementación de referencia en `soluciones` y los casos límite en `pruebas`.
- Mantén el código compatible con Python 3.11 y la biblioteca estándar. Cuando cambie el número de pruebas, actualiza el índice.
- Antes de abrir una pull request ejecuta los comandos de abajo. Describe el problema y el comportamiento comprobado en la propuesta.

```bash
python3 estudiar.py --soluciones
python3 cli.py datos/pedidos.jsonl --solucion
```

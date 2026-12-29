"""Ejecuta los retos locales y muestra qué temas conviene repasar."""

import argparse
import io
import re
import sys
import traceback
import unittest
from importlib import import_module
from pathlib import Path

import pruebas

RAIZ = Path(__file__).resolve().parent
DIAS = range(1, 39)


def leccion(dia):
    return next((RAIZ / "dias").glob(f"{dia:02}_*/README.md")).read_text(
        encoding="utf-8"
    )


def pendiente(dia):
    plantilla = RAIZ / f"retos/d{dia:02}.py"
    return any(
        linea.strip() == "raise NotImplementedError"
        or (dia in (21, 32) and linea.strip() == "pass")
        for linea in plantilla.read_text(encoding="utf-8").splitlines()
    )


def evaluar(dia, detallado):
    salida = io.StringIO()
    try:
        if pruebas.carpeta == "retos" and pendiente(dia):
            return "Pendiente", 0, ""
        modulo = import_module(f"pruebas.d{dia:02}")
        suite = unittest.defaultTestLoader.loadTestsFromModule(modulo)
        resultado = unittest.TextTestRunner(
            stream=salida, verbosity=2 if detallado else 1
        ).run(suite)
    except Exception:  # noqa: BLE001 - Aísla los fallos al importar cada reto y muestra su traza.
        return "Revisar", 0, traceback.format_exc()
    correcto = resultado.wasSuccessful() and resultado.testsRun > 0
    return "Superado" if correcto else "Revisar", resultado.testsRun, salida.getvalue()


def lesson_path(dia):
    root = RAIZ
    return next((root / "dias").glob(f"{dia:02}_*/README.md")).relative_to(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dia", type=int, nargs="?", help="Día del 1 al 38")
    modos = parser.add_mutually_exclusive_group()
    modos.add_argument("--soluciones", action="store_true", help="Probar la referencia")
    modos.add_argument("--progreso", action="store_true", help="Resumen sin trazas")
    modos.add_argument("--pista", action="store_true", help="Pista del día elegido")
    args = parser.parse_args()
    if args.dia is not None and args.dia not in DIAS:
        parser.error("Elige un día entre 1 y 38")
    if args.pista:
        if args.dia is None:
            parser.error("Indica el día, por ejemplo, estudiar.py 5 --pista")
        print(
            leccion(args.dia)
            .split("Necesito una pista</summary>")[1]
            .split("</details>")[0]
            .strip()
        )
        return 0
    pruebas.carpeta = "soluciones" if args.soluciones else "retos"
    print("Soluciones de referencia" if args.soluciones else "Tus retos")
    dias = [args.dia] if args.dia else DIAS
    total = 0
    pendientes = []
    revisar = []
    for dia in dias:
        titulo = re.search(r"^# (.+)$", leccion(dia), re.MULTILINE).group(1)
        estado, cantidad, informe = evaluar(dia, args.dia is not None)
        total += cantidad
        print(f"{estado:10}  {titulo}")
        if estado == "Pendiente":
            pendientes.append(dia)
        elif estado == "Revisar":
            revisar.append(dia)
        if not args.progreso and (args.dia or estado == "Revisar"):
            print(informe.strip())
    superados = len(dias) - len(pendientes) - len(revisar)
    print(f"\n{superados}/{len(dias)} retos superados · {total} pruebas ejecutadas")
    if revisar or pendientes:
        dia = (revisar or pendientes)[0]
        print(f"Abre {lesson_path(dia)} y completa retos/d{dia:02}.py")
        print(
            f"Para ver una pista, ejecuta {Path(sys.executable).name} estudiar.py {dia} --pista"
        )
    elif args.dia and args.dia < 30:
        print(f"Siguiente tema en {lesson_path(args.dia + 1)}")
    elif not args.soluciones:
        print("Pon a prueba lo aprendido en guias/repaso.md")
    return int(bool(revisar or (pendientes and not args.progreso)))


if __name__ == "__main__":
    sys.exit(main())

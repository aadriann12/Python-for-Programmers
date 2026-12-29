import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Resume pedidos en céntimos")
    parser.add_argument("archivo", type=Path)
    parser.add_argument("--solucion", action="store_true")
    args = parser.parse_args()
    if args.solucion:
        from soluciones.d30 import informe
    else:
        from retos.d30 import informe

    with args.archivo.open(encoding="utf-8") as lineas:
        print(json.dumps(informe(lineas), ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()

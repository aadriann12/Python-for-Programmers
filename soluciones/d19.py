def contar(ruta):
    with open(ruta, encoding="utf-8") as archivo:
        return sum(1 for linea in archivo if linea.strip())

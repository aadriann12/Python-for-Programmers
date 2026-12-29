def informe(lineas):
    import json

    totales = {}
    errores = 0
    for linea in lineas:
        try:
            pedido = json.loads(linea)
        except ValueError:
            errores += 1
            continue
        match pedido:
            case {"cliente": str(nombre), "importe": valor} if (
                nombre.strip() and type(valor) is int and valor >= 0
            ):
                clave = nombre.strip()
                totales[clave] = totales.get(clave, 0) + valor
            case _:
                errores += 1
    return {"totales": totales, "errores": errores}

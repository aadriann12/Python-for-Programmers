def activos(usuarios):
    return [u["nombre"].lower() for u in usuarios if u.get("activo")]

def proyecto(texto):
    import tomllib

    return tomllib.loads(texto)["project"]["name"]

def project_name(text):
    import tomllib

    return tomllib.loads(text)["project"]["name"]

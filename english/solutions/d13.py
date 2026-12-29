def active_names(users):
    return [u["name"].lower() for u in users if u.get("active")]

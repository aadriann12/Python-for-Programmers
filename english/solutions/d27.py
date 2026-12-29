def active(collection):
    rows = collection.find({"active": True}, {"name": 1, "_id": 0})
    return [row["name"] for row in rows]

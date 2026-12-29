class Batch:
    def __init__(self, data):
        self.data = tuple(data)

    def __iter__(self):
        return iter(self.data)

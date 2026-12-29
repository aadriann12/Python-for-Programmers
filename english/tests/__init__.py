"""Select the implementation before importing tests."""

from importlib import import_module

folder = "challenges"


def load(day, name):
    return getattr(import_module(f"{folder}.d{day:02}"), name)

import importlib.util

print(
    "pyreadr installed:",
    importlib.util.find_spec("pyreadr") is not None
)
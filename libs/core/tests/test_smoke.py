import importlib


def test_core_is_importable() -> None:
    assert importlib.import_module("aitools_core") is not None

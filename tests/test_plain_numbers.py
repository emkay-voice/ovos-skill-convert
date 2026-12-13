"""Whole numbers are said without a trailing '.0' (#1)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "convert_skill", Path(__file__).resolve().parent.parent / "__init__.py")


def _plain():
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod._plain


def test_whole_number_has_no_point_zero():
    plain = _plain()
    assert str(plain(384400.0)) == "384400"
    assert str(plain(10)) == "10"


def test_decimals_are_kept_and_rounded():
    plain = _plain()
    assert plain(2.54) == 2.54
    assert plain(1.234567) == 1.2346

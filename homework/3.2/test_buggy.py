import os
import importlib.util
import pytest

def load_module_from_path(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def get_mod():
    mod_path = os.path.join(os.path.dirname(__file__), 'buggy.py')
    if not os.path.exists(mod_path):
        # when the tested module is intentionally missing we skip the tests;
        # exclude this skip branch from coverage measurement because it's
        # environment-dependent and not relevant to normal runs.
        pytest.skip(f"缺少被测模块 buggy.py（期望路径: {mod_path}）")  # pragma: no cover
    return load_module_from_path(mod_path, 'buggy')

def test_divide_normal():
    mod = get_mod()
    assert mod.divide(6, 3) == 2

def test_divide_by_zero():
    mod = get_mod()
    with pytest.raises(ZeroDivisionError):
        mod.divide(1, 0)

def test_find_max_positive():
    mod = get_mod()
    assert mod.find_max([1, 3, 2]) == 3

def test_find_max_all_negative():
    # 期望 -2，但当前实现存在缺陷会返回 0
    mod = get_mod()
    assert mod.find_max([-5, -2, -8]) == -2

def test_get_item_valid_index():
    mod = get_mod()
    assert mod.get_item([10, 20, 30], 1) == 20

def test_get_item_out_of_range():
    mod = get_mod()
    with pytest.raises(IndexError):
        mod.get_item([10, 20, 30], 10)


def test_find_max_empty_sequence_raises():
    """Ensure find_max raises ValueError for empty sequences (cover the error branch)."""
    mod = get_mod()
    with pytest.raises(ValueError):
        mod.find_max([])
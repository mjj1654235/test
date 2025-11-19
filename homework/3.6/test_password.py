import os
import importlib.util
import pytest

def load_module_from_path(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# 假定被测实现放在同目录下 password.py，确保实现函数名为 isValidPassword
def get_mod():
    mod_path = os.path.join(os.path.dirname(__file__), 'password.py')
    if not os.path.exists(mod_path):
        # environment-dependent skip for missing implementation file
        pytest.skip(f"缺少被测模块 password.py（期望路径: {mod_path}）")  # pragma: no cover
    return load_module_from_path(mod_path, 'password')

def test_min_length_valid():
    mod = get_mod()
    assert mod.isValidPassword("a1b2c3") is True

def test_max_length_valid():
    mod = get_mod()
    assert mod.isValidPassword("a1a1a1a1a1a1") is True

def test_below_min_length_invalid():
    mod = get_mod()
    assert mod.isValidPassword("abcde") is False

def test_above_max_length_invalid():
    mod = get_mod()
    assert mod.isValidPassword("abcdefghijklm1") is False

def test_digits_only_invalid():
    mod = get_mod()
    assert mod.isValidPassword("123456") is False

def test_letters_only_invalid():
    mod = get_mod()
    assert mod.isValidPassword("abcdef") is False
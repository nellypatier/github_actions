# Remove not user : import pytest

def test_calc_addition():
    output = 2 + 4
    assert output == 6


def test_calc_subtraction():
    # Teste le résultat de 2 - 4
    output = 2 - 4
    assert output == -2


def test_calc_multiply():
    # Teste le résultat de 2 * 4
    output = 2 * 4
    assert output == 8


def test_coucou():
    # Teste si le résultat est « hello »
    output = "hello"
    assert output == "hello"

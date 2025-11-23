import pytest
from M1S2_calculatorapp import Calculator


@pytest.fixture
def calc():
    return Calculator()


def test_addition(calc):
    assert calc.addition(2.2) == 2.2
    assert calc.addition(3) == 5.2


def test_subtraction(calc):
    assert calc.subtraction(5) == -5
    assert calc.subtraction(3) == -8
    assert calc.subtraction(-3) == -5


def test_multiplication(calc):
    assert calc.multiplication(3) == 0
    assert calc.addition(2) == 2
    assert calc.multiplication(5) == 10
    assert calc.multiplication(-2) == -20


def test_division(calc):
    assert calc.division(2) == 0
    assert calc.addition(6) == 6
    assert calc.division(2) == 3
    assert calc.division(0) == 3


def test_root_n(calc):
    assert calc.subtraction(-1) == 1
    assert calc.root_n(2) == 1
    assert calc.subtraction(3) == -2
    assert calc.root_n(2) == -2
    assert calc.addition(10) == 8
    assert calc.root_n(2) == 2.8284271247461903


def test_reset_memory(calc):
    assert calc.subtraction(2) == -2
    assert calc.reset_memory() == None


def test_return_memory(calc):
    assert calc.addition(2) == 2
    assert calc.return_memory() == 2
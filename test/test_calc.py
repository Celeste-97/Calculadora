import pytest
from calc.operaciones import suma, division, multiplicacion

# Casos de prueba:

def test_sumarPositivos(numeros):
    a,b = numeros #desempaquetar
    assert suma(a,b) == 12

def test_sumarNegativos():
    assert suma(-2,-3) == -5

def test_multiplicar(numeros):
    assert multiplicacion(*numeros) == 20 
# decorador/empaquetador: generar datos para despues usarlos en los tests.

import pytest

@pytest.fixture #-> fixture guarda numeros
def numeros():
    return 10,2

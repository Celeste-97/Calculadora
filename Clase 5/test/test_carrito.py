import pytest
from app.carritoFunciones import agregarProducto

def test_agregarProducto(carritoVacio,productoMouse):
    resultado = agregarProducto(carritoVacio,productoMouse)

    assert len(resultado) > 0
    assert resultado[0]["Nombre"] == "Mouse"

def test_validarNombre(carritoVacio,productoMouse):
    resultado = agregarProducto(carritoVacio,productoMouse)
    assert resultado[0]["Nombre"] == "Mouse"

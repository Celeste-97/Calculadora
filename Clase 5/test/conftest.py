import pytest 

#carpeta conftest permite usar los archivos sin la necesidad de importarlos

@pytest.fixture
def productoMouse():
    return {"Nombre":"Mouse","Precio":2000}

@pytest.fixture
def carritoVacio(): 
    return []

@pytest.fixture
def productosCarrito():
    return [
        {"Nombre":"Mouse","Precio":2000},
        {"Nombre":"Teclado","Precio":4000},
        {"Nombre":"Ram","Precio":5000},
        {"Nombre":"Laptop","Precio":9000}]
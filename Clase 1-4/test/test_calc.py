import pytest
from calc.operaciones import suma, resta, division, multiplicacion, potencia

# Casos de prueba:

def test_sumarPositivos(numeros):
    a,b = numeros #desempaquetar
    assert suma(a,b) == 12

# parametrize evalúa mas de un caso de prueba
# recibe un string y un objeto dentro de una lista
# recibe tres strings, el primero y segundo recibe los dos numeros
# el tercero recibe el resultado


@pytest.mark.parametrize("a,b,resultado",[
    (3,3,6),
    (5,15,20),
    (6,6,12)
],
ids=["caso 1","caso 2", "caso 3"] #-> ID para cada caso
) #numero, numero, resultado

def test_sumarCasosP(a,b,resultado):
    assert suma(a,b) == resultado


#mark personalizados, meter en cajita los test.
#creo en root una carpeta pytest.ini
@pytest.mark.suma #-> ya no va paramet, sino lo que habia en markers
# se ejecuta como pytest -m(de modulo) suma(la etiqueta)

def test_sumarNegativos():
    assert suma(-2,-3) == -5

#def test_multiplicar(numeros):
#    assert multiplicacion(*numeros) == 20 

#Generacion de reportes html en pytest
#ejecucion de los param:
#pytest --html=report.html --self-contained-html
def suma(a:int, b:int)->int:
    return  a + b

def resta(a:int, b:int)->int:
    resultado = a - b
    if resultado < 0:
        raise ValueError("El resultado debe ser mayor a cero.")
    else:
        return resultado

    #o:
    #try:
    #    return num1 - num2
    #except ValueError:
    #    print("El resultado debe ser mayor a cero.")

def division(a:int, b:int)->float:
    try:
        return round (a / b, 2)
    except ZeroDivisionError:
        return("Resultado: Error, no se puede dividir por cero.")

def multiplicacion(a:int, b:int)->int:
    return a * b

def potencia(a:int, b:int)->int:
    return a ** b


from calc.operaciones import suma, resta, division, multiplicacion, potencia
from calc.utils import pedirNumero, pedirOpcion

while True:
    a = pedirNumero("ingrese el primer numero: ")
    b = pedirNumero("ingrese el segundo numero: ")
    opcion = pedirOpcion("ingrese una opcion: ")

    match opcion:
        case 1:
            print("Resultado:", suma(a,b))
        case 2:
            print("Resultado:", resta(a,b))
        case 3:
            print("Resultado:", division(a,b))
        case 4:
            print("Resultado:", multiplicacion(a,b))
        case 5:
            print("Resultado:", potencia(a,b))

    exit = input(str("\n¿Quiere realizar otra operación?:\nIndique S para si, N para salir: ")).upper()
    if exit == "N":
        print("Cálculo finalizado.")
        break


    
        
#ejecuta todo desde la flecha y correr por teminal: py -m calc.calculadora
#para pararme en la carpeta: cd "e:\Universidad\Testing Automatizacion"
        
 
    

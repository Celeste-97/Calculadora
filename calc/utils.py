def pedirOpcion(mensaje):
    print("\nOpciones:\n\n1.Suma\n2.Resta\n3.Division\n4.Multiplicacion\n5.Potencia\n")

    opcion = pedirNumero(mensaje)

    if opcion < 1 or opcion > 5:
        print("Ingrese un numero valido")
    else:
        return opcion

def pedirNumero(mensaje: str)->int:
    numero = int(input(mensaje))
    return numero


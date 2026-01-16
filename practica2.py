import os

def suma(a, b):
    resultado = a + b
    return resultado

def resta(a, b):
    resultado = a - b
    return resultado

def multiplicacion(a, b):
    resultado = a * b
    return resultado

def division(a, b):
    resultado = a / b
    return resultado

def main():
    print("MENUSITO")
    print("1- Sumar")
    print("2- Restar")
    print("3- Multiplicar")
    print("4- Dividir")
    print("5- Salir")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 5:
        print("terminado")
        exit()

    numero1 = int(input("Ingrese el primer numero: "))
    numero2 = int(input("Ingrese el segundo numero: "))

    if opcion == 1:
        print("Resultado:", suma(numero1, numero2))

    elif opcion == 2:
        print("Resultado:", resta(numero1, numero2))

    elif opcion == 3:
        print("Resultado:", multiplicacion(numero1, numero2))

    elif opcion == 4:
        print("Resultado:", division(numero1, numero2))

    else:
        print("Opcion no valida")

    os.system("pause")
    os.system("cls")
    main()

main()

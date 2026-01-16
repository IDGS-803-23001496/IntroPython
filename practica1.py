a = int(input("Ingrese un numero: "))
b = int(input("Ingrese cuantas veces se sumaran: "))

resultado = 0
contador = 0

print("Operacion:")

while contador < b:
    resultado = resultado + a
    print(a, end="")
    contador = contador + 1

    if contador < b:
        print(" + ", end="")

print("\nEl resultado es:", resultado)


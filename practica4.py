'''
pedir al usuario que ingrese 20 numeros repetidos 
y sin repetir los almacene en una lista y luego muestre 
la lista ordenada de menor a mayor, tambien nos diga 
cuantos son repetidos y cuantas veces se repitieron 
separarlos entre pares e inpares

'''


numeros = []
pares = []
impares = []
repetidos = {}

for i in range(20):
    n = int(input("Ingresa un número: "))
    numeros.append(n)


for n in numeros:
    if n in repetidos:
        repetidos[n] += 1
    else:
        repetidos[n] = 1

    if n % 2 == 0:
        if n not in pares:
            pares.append(n)
    else:
        if n not in impares:
            impares.append(n)


print(numeros)
print("\nLista ordenada de menor a mayor:")
print(sorted(numeros))


print("\nNúmeros repetidos y sus repeticiones:")
for numero, cantidad in repetidos.items():
    if cantidad > 1:
        print(f"{numero} - {cantidad}")


print("\nNúmeros pares:", sorted(pares))
print("Números impares:", sorted(impares))



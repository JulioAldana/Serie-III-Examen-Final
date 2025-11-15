suma = 0
print("Números pares del 1 al 30:")
for i in range(2, 31, 2):  # De 2 a 30, de 2 en 2
    print(i, end=" ")
    suma += i

print(f"\n\nLa suma de los números pares del 1 al 30 es: {suma}")
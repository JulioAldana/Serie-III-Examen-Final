n = 8
print("Tabla del 8 invertida (números pares):")
for i in range(10, 0, -1):  # De 10 a 1 (invertido)
    if i % 2 == 0:  # Solo números pares
        print(f"{n} x {i} = {n * i}")
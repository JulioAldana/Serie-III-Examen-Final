n = 8
i = 10
print("Tabla del 8 invertida (números impares):")
while i >= 1:
    if i % 2 != 0:  # Solo números impares
        print(f"{n} x {i} = {n * i}")
    i -= 1
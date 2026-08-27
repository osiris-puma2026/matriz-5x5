matriz = [[0 for _ in range(5)] for _ in range(5)]

# Ingreso de los 25 valores
print("Ingrese los 25 valores de la matriz:")

for i in range(5):
    for j in range(5):
        matriz[i][j] = int(
            input(f"Ingrese el valor para la posición [{i}][{j}]: ")
        )

# Convertir los valores de la matriz en una lista
valores = []

for i in range(5):
    for j in range(5):
        valores.append(matriz[i][j])

# Ordenar los valores de menor a mayor
valores.sort()

# Colocar nuevamente los valores ordenados en la matriz
posicion = 0

for i in range(5):
    for j in range(5):
        matriz[i][j] = valores[posicion]
        posicion += 1

# Mostrar únicamente la matriz ordenada
print("\nMatriz ordenada:")

for i in range(5):
    for j in range(5):
        print(matriz[i][j], end="\t")
    print()
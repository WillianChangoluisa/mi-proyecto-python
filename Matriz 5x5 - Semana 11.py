matrix = [
    [0 for _ in range(5)] for _ in range(5)]
#El usuario debe ingresar valores para la matrix
for i in range(5):
    for j in range(5):
      valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
      matrix[i][j] = valor
print("\nMatrix ingresada:")
for i in range(5):
    for j in range(5):
        print(matrix[i][j], end="\t")
    print()
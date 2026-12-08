def ordenar_matriz(lista, orden="Asc"):
    arr = lista[:]
    n = len(arr)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            condicion = arr[j] > arr[j + 1] if orden == "Asc" else arr[j] < arr[j + 1]
            if condicion:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

print(ordenar_matriz([8, 2, 9, 4, 6], "Asc"))   # [2, 4, 6, 8, 9]
print(ordenar_matriz([8, 2, 9, 4, 6], "Desc"))  # [9, 8, 6, 4, 2]
def numeros_faltantes(arr):
    if not isinstance(arr, list) or len(arr) == 0:
        raise ValueError("La entrada debe ser una lista no vacía.")

    for i, val in enumerate(arr):
        if not isinstance(val, int) or isinstance(val, bool):
            raise ValueError("Todos los elementos deben ser números enteros.")
        if i > 0 and val <= arr[i - 1]:
            raise ValueError("La lista debe estar ordenada de menor a mayor y sin repetidos.")

    faltantes = []
    for i in range(len(arr) - 1):
        faltantes.extend(range(arr[i] + 1, arr[i + 1]))

    return faltantes

print(numeros_faltantes([1, 3, 5, 9]))  # [2, 4, 6, 7, 8]
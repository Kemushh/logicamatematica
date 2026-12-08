def segundo_mas_grande(lista):
    mayor = segundo = float("-inf")

    for num in lista:
        if num > mayor:
            segundo, mayor = mayor, num
        elif segundo < num < mayor:
            segundo = num

    return None if segundo == float("-inf") else segundo

print(segundo_mas_grande([10, 5, 20, 20, 8]))  # 10
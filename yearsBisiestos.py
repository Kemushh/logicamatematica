def proximos_bisiestos(anio):
    c, a = 0, anio + 1
    while c < 30:
        if (a % 4 == 0 and a % 100 != 0) or a % 400 == 0:
            print(a); c += 1
        a += 1

proximos_bisiestos(2024)
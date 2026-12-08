def dibujar_marco(texto):
    palabras = texto.split()
    if not palabras:
        return

    max_len = max(len(p) for p in palabras)
    borde = "*" * (max_len + 4)

    print(borde)
    for palabra in palabras:
        print(f"* {palabra.ljust(max_len)} *")
    print(borde)

dibujar_marco("¿Qué te parece el reto?")
def zodiaco_chino(anio):
    elementos = ["madera", "fuego", "tierra", "metal", "agua"]
    animales = [
        "rata", "buey", "tigre", "conejo", "dragón", "serpiente",
        "caballo", "oveja", "mono", "gallo", "perro", "cerdo"
    ]

    diff = anio - 1984
    elemento = elementos[(diff // 2) % 5]
    animal = animales[diff % 12]

    return f"{anio}: {elemento} {animal}"

print(zodiaco_chino(1984))  # 1984: madera rata
print(zodiaco_chino(2024))  # 2024: madera dragón
print(zodiaco_chino(1983))  # 1983: agua cerdo
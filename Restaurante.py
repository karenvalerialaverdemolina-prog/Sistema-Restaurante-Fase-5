menu_restaurante = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Jugo", "Bebida", 9000],
    ["Cafe", "Bebida", 12000]
]
# FUNCION
def calcular_precio_final(categoria, precio_base):

    if categoria == "Comida Rapida" and precio_base > 20000:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final
# MENU PRINCIPAL
while True:
    
    print("\n===== MENU RESTAURANTE =====")
    print("1. Ver productos")
    print("2. Salir")

    opcion = input("Digite una opcion: ")

    # OPCION 1
    if opcion == "1":

        print("\nProducto\tPrecio Base\tPrecio Final")

        for producto in menu_restaurante:

            nombre = producto[0]
            categoria = producto[1]
            precio_base = producto[2]

            precio_final = calcular_precio_final(
                categoria,
                precio_base
            )

            print(f"{nombre}\t${precio_base}\t\t${precio_final}")

    # OPCION 2
    elif opcion == "2":

        print("Programa finalizado")
        break

    # OPCION INVALIDA
    else:

        print("Opcion invalida")
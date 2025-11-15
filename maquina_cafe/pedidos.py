# pedidos.py
ARCHIVO_PEDIDOS = "pedidos.txt"

def pedir_cafe():
    print("\nElige el café que prefieras:")
    print("1. Expreso")
    print("2. Capuchino")
    print("3. Latte")
    print("4. Americano")

    opcion = input("Opción: ")

    cafes = {
        "1": "expreso",
        "2": "capuchino",
        "3": "latte",
        "4": "americano"
    }
    # la elección y el guardado en archivo se implementarán más adelante

    if opcion in cafes:  # valida contra las keys
        cafe_elegido = cafes[opcion]
        print("Has pedido un " + cafe_elegido + ". Preparando tu café")
        # escritura en modo append con UTF-8
        with open(ARCHIVO_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(cafe_elegido + "\n")
    else:
        print("Opción no válida. Por favor, intenta de nuevo.")
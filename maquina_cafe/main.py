from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import ver_historial

def main():
    while True:
        # mostrar el menú principal
        mostrar_menu()

        # pedir opción al usuario
        opcion = input("Selecciona una opción: ")
        
        if opcion == "1":
            # pedir un café 
            pedir_cafe()
        elif opcion == "2":
            # ver historial (se implementará leyendo un archivo)
            ver_historial()
        elif opcion == "3":
            print("\n Muchas gracias por haber tomado nuestros riquísimos cafés.")
            break
        else:
            print("Opción inválida. Por favor, indique una de las opciones sugeridas.")
2
if __name__ == "__main__":
    main()
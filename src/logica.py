def mostrar_menu():
    print("\n--- Menú del Taxímetro ---")
    print("1. Iniciar viaje")
    print("2. Finalizar viaje")
    print("3. Ver tarifa acumulada")
    print("0. Salir")

def main():
    print("Bienvenido al taxímetro")
    
    opcion = None
    while opcion != "0":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            print("Viaje iniciado...")
        elif opcion == "2":
            print("Viaje finalizado.")
        elif opcion == "3":
            print("Mostrando tarifa acumulada...")
        elif opcion == "0":
            print("Saliendo del taxímetro...")
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()

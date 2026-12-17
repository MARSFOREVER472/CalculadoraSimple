import math

def mostrar_menu():
    print("\n--- ¡¡¡Bienvenido!!! ---")
    print("\n--- Elige una opción para comenzar ---")
    print("1.- Sumar")
    print("2.- Restar")
    print("3.- Multiplicar")
    print("4.- Dividir")
    print("5.- Potencia")
    print("6.- Raíz Cuadrada")
    print("7.- Seno (grados)")
    print("8.- Coseno (grados)")
    print("9.- Tangente (grados)")
    print("10.- Salir")

def calculadora():
    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-10): ")

        if opcion == "10":
            print("¡Hasta luego!")
            break

        if opcion in ["1", "2", "3", "4", "5"]:
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Por favor, introduce un número válido.")
                continue

            if opcion == "1":
                print(f"Resultado: {num1 + num2}")
            elif opcion == "2":
                print(f"Resultado: {num1 - num2}")
            elif opcion == "3":
                print(f"Resultado: {num1 * num2}")
            elif opcion == "4":
                if num2 == 0:
                    print("Error: No se puede dividir entre cero.")
                else:
                    print(f"Resultado: {num1 / num2}")
            elif opcion == "5":
                print(f"Resultado: {math.pow(num1, num2)}")

        elif opcion in ["6", "7", "8", "9"]:
            try:
                num = float(input("Ingresa el número o ángulo: "))
            except ValueError:
                print("Por favor, introduce un número válido.")
                continue

            if opcion == "6":
                if num < 0:
                    print("Error: No existe raíz cuadrada real de un número negativo.")
                else:
                    print(f"Resultado: {math.sqrt(num)}")
            elif opcion == "7":
                rad = math.radians(num)
                print(f"Resultado: {math.sin(rad):.4f}")
            elif opcion == "8":
                rad = math.radians(num)
                print(f"Resultado: {math.cos(rad):.4f}")
            elif opcion == "9":
                rad = math.radians(num)
                print(f"Resultado: {math.tan(rad):.4f}")
        else:
            print("Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    calculadora()

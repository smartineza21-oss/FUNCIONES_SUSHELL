import os
os.system("cls")

def estudiante(lista, nombre, nota):
    estudiante = {"nombre": nombre,"nota": nota}
    lista.append(estudiante)


def mostrar_estudiantes(lista):
    if not lista:
        print("No hay estudiantes registrados.\n")
    else:
        print("\nLista de estudiantes:")
        for i, est in enumerate(lista, 1):
            print(f"{i}. Nombre: {est['nombre']} - Nota: {est['nota']}")
        print()


def calcular_promedio(lista):
    if not lista:
        return 0
    suma = sum(est["nota"] for est in lista)
    return suma / len(lista)


estudiantes = []

while True:
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Calcular promedio")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        nota = float(input("Nota: "))
        estudiante(estudiantes, nombre, nota)

    elif opcion == "2":
        mostrar_estudiantes(estudiantes)

    elif opcion == "3":
        promedio = calcular_promedio(estudiantes)
        print(f"Promedio general: {promedio:.2f}\n")

    elif opcion == "4":
        break

    else:
        print("Opción inválida\n")
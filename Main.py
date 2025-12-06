
from Funciones import *
from Inputs import *
import os

participantes = [
    "Juan Perez",
    "Ana Gomez",
    "Lucas Fernandez",
    "Mariana Lopez",
    "Pedro Alvarez",
    "Sofia Ruiz"
]

#MAS DE UN JURADO ESTRICTO
# matriz_calificaciones = [
#     [5, 5, 9],   
#     [5, 5, 7],   
#     [5, 5, 10],  
#     [5, 5, 8],   
#     [5, 5, 8],   
#     [5, 5, 6]    
# ]

#EMPATE
matriz_calificaciones = [
    [7, 8, 1],   
    [5, 6, 6],   
    [9, 9, 1],   
    [4, 4, 4],   
    [10, 8, 9],  
    [8, 8, 7]    
]

# matriz_calificaciones = [
#    [7, 8, 9],
#    [5, 6, 6],
#    [9, 9, 10],
#    [4, 5, 4],
#    [10, 9, 10],
#    [8, 8, 8]
# ]

#participantes = crear_array(6,"")
#matriz_calificaciones = crear_matriz(6,3,0)
bandera_participantes = True
bandera_calificaciones = True

while True:
    mostrar_menu()
    opcion = ingresar_entero_en_rango("Su opción: ", 1, 9)
    if opcion == 1: 
        bandera_participantes = cargar_nombres(participantes)
    elif opcion == 2:
        if bandera_participantes:
            if cargar_calificaciones(matriz_calificaciones, participantes) == True:
                print("Carga realizada con éxito.")
                bandera_calificaciones = True
            else:
                print("Hubo un error en la carga.")
        else:
            print("\nError: primero debe cargar los participantes.\n")
    elif opcion == 3:
        if bandera_participantes and bandera_calificaciones:
            mostrar_calificaciones(matriz_calificaciones, participantes)
        else:
            print("\nError: primero debe cargar participantes y calificaciones.\n")
    elif opcion == 4:
        if bandera_participantes and bandera_calificaciones:
            filtrar_participantes_promedio(matriz_calificaciones, participantes, 4)
        else:
            print("\nError: primero debe cargar participantes y calificaciones.\n")
    elif opcion == 5:
        if bandera_participantes and bandera_calificaciones:
            filtrar_participantes_promedio(matriz_calificaciones, participantes, 8)
        else:
            print("\nError: primero debe cargar participantes y calificaciones.\n")
    elif opcion == 6:
        if bandera_calificaciones:
            mostrar_jurado_mas_estricto(matriz_calificaciones)
        else:
            print("\nNo fue posible identificar al jurado más estricto.\n")
    elif opcion == 7:
        if bandera_participantes and bandera_calificaciones:
            mostrar_ganador(matriz_calificaciones, participantes)
        else:
            print("\nNo fue posible identificar al ganador.\n")
    elif opcion == 8:
        if bandera_participantes and bandera_calificaciones:
            texto = input("Ingrese apellido o parte del apellido a buscar: ")
            buscar_por_apellido(participantes, matriz_calificaciones, texto)
        else:
            print("\nError al realizar la búsqueda.\n")
    elif opcion == 9:
        print("Saliendo...")
        break
    
    input("Toque cualquier boton para continuar...")
    os.system("clear")
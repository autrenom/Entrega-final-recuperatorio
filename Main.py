from Funciones import *
from Inputs import *
import os

# participantes = crear_array(6,"")
# matriz_calificaciones = crear_matriz(6,3,0)

participantes = [
    "Juan Perez",
    "Ana Gomez",
    "Lucas Fernandez",
    "Mariana Gomez",
    "Pedro Alvarez",
    "Sofia Ruiz"
]


# matriz_calificaciones = [
#    [7, 8, 9],
#    [5, 6, 6],
#    [9, 9, 10],
#    [4, 5, 4],
#    [10, 9, 10],
#    [8, 8, 8]
# ]

#MAS DE UN JURADO ESTRICTO
# matriz_calificaciones = [
#     [5, 5, 9],   
#     [5, 5, 7],   
#     [5, 5, 10],  
#     [5, 5, 8],   
#     [5, 5, 8],   
#     [5, 5, 6]    
# ]

# #EMPATE
matriz_calificaciones = [
    [7, 8, 9],   
    [5, 6, 6],   
    [9, 9, 9],   
    [4, 4, 4],   
    [10, 8, 9],  
    [8, 8, 7]    
]


bandera_participantes = True 
bandera_calificaciones = True


while True:
    mostrar_menu()
    opcion = int(input("Su opcion: "))
    while opcion > 9 or opcion < 1:
        opcion = int(input("Reingrese su opcion (1-9): "))
    if opcion == 1: 
        bandera_participantes = cargar_nombres(participantes)
    elif opcion == 2 and bandera_participantes == True:
        if cargar_calificaciones(matriz_calificaciones, participantes) == True:
            print("Carga realizada con éxito.")
            bandera_calificaciones = True
        else:
            print("Hubo un error en la carga.")
    elif opcion == 3 and bandera_calificaciones == True and bandera_participantes == True:
        if mostrar_calificaciones(matriz_calificaciones,participantes) == False:
            print("Error al mostrar las calificaciones")
    elif opcion == 4 and bandera_participantes == True and bandera_calificaciones == True:
        filtrar_participantes_promedio(matriz_calificaciones, participantes, 4)
    elif opcion == 5 and bandera_participantes == True and bandera_calificaciones == True:
        filtrar_participantes_promedio(matriz_calificaciones, participantes, 8)
    elif opcion == 6 and bandera_calificaciones == True:
        if jurado_mas_estricto(matriz_calificaciones) == False:
            print("No fue posible identificar al jurado más estricto.")
    elif opcion == 7 and bandera_participantes == True and bandera_calificaciones == True:
        if mostrar_ganador(matriz_calificaciones, participantes) == False:
            print("No fue posible determinar al ganador.")
    elif opcion == 8 and bandera_participantes == True and bandera_calificaciones == True:
        texto = input("Ingrese apellido o parte del apellido a buscar: ")
        buscar_por_apellido(participantes, matriz_calificaciones, texto)
    elif opcion == 9:
        print("Saliendo...")
        break
    
    input("Toque cualquier boton para continuar...")
    os.system("clear")
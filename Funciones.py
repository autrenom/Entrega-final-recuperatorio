from Inputs import *

def mostrar_menu():
    print("1.Cargar participante")
    print("2.Cargar calificaciones")
    print("3.Mostrar calificaciones")
    print("4.Participantes con promedio mayor a 4")
    print("5.Participantes con promedio mayor a 8")
    print("6.Jurado mas estricto")
    print("7.Mostrar ganador")
    print("8.Buscar participante por apellido")
    print("9.Salir")


def crear_matriz(cantidad_filas:int,cantidad_columnas:int,valor_inicial:any) -> list:
    matriz = []
    for i in range(cantidad_filas):
        fila = [valor_inicial] * cantidad_columnas
        matriz += [fila]
        
    return matriz


def crear_array(cantidad_elementos:int,valor_inicial:any) -> list:
    array = [valor_inicial] * cantidad_elementos
    return array



#FUNCIONES DE CARGA

def cargar_nombres(array_nombres: list) -> bool:

    if type(array_nombres) == list and len(array_nombres) > 0:
        print("\nCarga de Participantes")
        for i in range(len(array_nombres)):
            nombre_participante = ingresar_nombre_apellido(f"Ingrese nombre y apellido del participante {i + 1}: ")
            array_nombres[i] = nombre_participante
        print("\nCarga completada correctamente.")
        retorno = True
    else:
        print("Error. La carga no se realizó correctamente.")
        retorno = False

    return retorno


def cargar_calificaciones(matriz_calificaciones:list, participantes:list) -> bool:
    retorno = False
    
    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:
        for fil in range(len(matriz_calificaciones)):
                print(f"\nCarga de calificaciones de {participantes[fil]}")
                for col in range(len(matriz_calificaciones[fil])):
                    calificacion = ingresar_entero_en_rango(f"Ingrese la nota del jurado {col + 1} (1-10): ", 1, 10)
                    matriz_calificaciones[fil][col] = calificacion
                    retorno = True
    
    return retorno

#MOSTRAR
def mostrar_calificaciones(matriz_calificaciones:list, participantes:list) -> bool:
    retorno = False
    
    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:
        for i in range(len(participantes)):
            if type(matriz_calificaciones[i]) == list:
                mostrar_calificacion(participantes, matriz_calificaciones, i)
                print("")  
                retorno = True
    else:
        print("Error: no hay datos cargados para mostrar.")

    return retorno

def mostrar_calificacion(participantes: list, matriz_calificaciones: list, indice: int) -> None:
    mostrar_datos_participante(participantes[indice])
    mostrar_notas_participante(matriz_calificaciones, indice)

    promedio = calcular_promedio_participante(matriz_calificaciones, indice)

    print(f"Promedio: {promedio}")

def mostrar_datos_participante(nombre_apellido: str) -> None:

    nombre_apellido_separados = separar_nombre_apellido(nombre_apellido)
    nombre = nombre_apellido_separados[0]
    apellido = nombre_apellido_separados[1]

    print(f"Nombre: {nombre}")
    print(f"Apellido: {apellido}")

def mostrar_notas_participante(matriz_calificaciones: list, fila: int) -> None:
    for col in range(len(matriz_calificaciones[fila])):
        print(f"Puntuacion Jurado {col + 1}: {matriz_calificaciones[fila][col]}")

#PROMEDIOS
def obtener_total(lista: list) -> int:
    total = 0
    for i in range(len(lista)):
        total += lista[i]
    return total

def calcular_promedio(acumulador:int | float, contador: int,mensaje_error:str = "ERROR") -> float | int | str:
    if contador != 0:
        promedio = acumulador / contador
        
        if promedio == int(promedio):
            promedio = int(promedio)
    else:
        promedio = mensaje_error
        
    return promedio

def calcular_promedio_participante(matriz: list, fila: int) -> float:
    total = obtener_total(matriz[fila])
    cantidad = len(matriz[fila])

    promedio = calcular_promedio(total, cantidad)
    promedio_redondeado = round(promedio, 2)

    return promedio_redondeado


#FILTROS

def filtrar_participantes_promedio(matriz_calificaciones:list, participantes:list, promedio_minimo:float) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:

        print(f"\nParticipantes con promedio mayor a {promedio_minimo}:\n")

        for fil in range(len(participantes)):
            promedio = calcular_promedio_participante(matriz_calificaciones, fil)

            if promedio > promedio_minimo:
                mostrar_calificacion(participantes, matriz_calificaciones, fil)
                print("")
                retorno = True

        if retorno == False:
            print(f"No hay participantes con promedio mayor a {promedio_minimo}.\n")

    else:
        print("Error: datos no válidos.")

    return retorno


def mostrar_jurado_mas_estricto(matriz_calificaciones: list) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:

        promedios_jurados = crear_array(len(matriz_calificaciones[0]), 0)

        # Calcular promedio de cada jurado
        for col in range(len(matriz_calificaciones[0])):
            promedio = calcular_promedio_jurado(matriz_calificaciones, col)
            promedios_jurados[col] = promedio

        
        peor_promedio = obtener_minimo(promedios_jurados)

        print("\nJurado(s) más estricto(s):\n")

        # Mostrar todos los jurados que empatan
        for j in range(len(promedios_jurados)):
            if promedios_jurados[j] == peor_promedio:
                print("Jurado", j + 1, "- Promedio:", round(peor_promedio, 2))
                retorno = True

    else:
        print("Error: datos no cargados.")

    return retorno

def calcular_promedio_jurado(matriz: list, col: int) -> float:
    valores = []
    for fil in range(len(matriz)):
        valores.append(matriz[fil][col])

    total = obtener_total(valores)
    cantidad = len(valores)
    promedio = calcular_promedio(total, cantidad)
    promedio_redondeado = round(promedio, 2)

    return promedio_redondeado

def obtener_minimo(lista: list) -> float:
    minimo = lista[0]
    for i in range(1, len(lista)):
        if lista[i] < minimo:
            minimo = lista[i]
    return minimo

def obtener_maximo(lista: list) -> float:
    maximo = lista[0]
    for i in range(1, len(lista)):
        if lista[i] > maximo:
            maximo = lista[i]
    return maximo

#MOSTRAR GANADOR

def mostrar_ganador(matriz_calificaciones: list, participantes: list) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:

        print("\nGanador(es) del certamen:\n")

        # array para almacenar los promedios
        promedios = crear_array(len(participantes), 0)

        #promedio de cada participante
        for fil in range(len(participantes)):
            promedio = calcular_promedio_participante(matriz_calificaciones, fil)
            promedios[fil] = promedio

        
        mayor_promedio = obtener_maximo(promedios)

        # Contar si hay empates
        cantidad_ganadores = 0
        for i in range(len(promedios)):
            if promedios[i] == mayor_promedio:
                cantidad_ganadores += 1

        # Mostrar todos los ganadores
        for i in range(len(promedios)):
            if promedios[i] == mayor_promedio:
                mostrar_calificacion(participantes, matriz_calificaciones, i)
                print("")
                retorno = True

        if cantidad_ganadores > 1:
            print("Hay un empate. Todavía no hay un ganador definitivo.")

    else:
        print("No es posible determinar al ganador: faltan datos.")

    return retorno


#BUSCAR POR APELLIDO

def buscar_por_apellido(participantes: list, matriz_calificaciones: list, texto_buscado: str) -> bool:
    retorno = False

    if type(participantes) == list and len(participantes) > 0 and type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:

        print("\n Resultados de la búsqueda \n")

        texto_buscado = convertir_a_minuscula(texto_buscado)

        encontre = False

        for i in range(len(participantes)):

            partes = separar_nombre_apellido(participantes[i])
            apellido = partes[1]
            apellido = convertir_a_minuscula(apellido)

            # Coincidencia  
            coincide = True
            if len(texto_buscado) > len(apellido):
                coincide = False  # si lo buscado es más largo que el apellido no se puede hacer
            else:
                for k in range(len(texto_buscado)):
                    if texto_buscado[k] != apellido[k]:
                        coincide = False
                        break

            # Si coincide me muestra los datos
            if coincide:
                mostrar_calificacion(participantes, matriz_calificaciones, i)
                print("")
                encontre = True
                retorno = True

        # Si no hubo coincidencias
        if encontre == False:
            print("No se encontraron participantes.")

    else:
        print("No es posible realizar la búsqueda: faltan datos.")

    return retorno

def convertir_a_minuscula(palabra: str) -> str:
    palabra_en_minuscula = ""

    for c in palabra:
        codigo = ord(c)

        # convertir sumando 32
        if 65 <= codigo <= 90:
            codigo += 32

        palabra_en_minuscula += chr(codigo)

    return palabra_en_minuscula

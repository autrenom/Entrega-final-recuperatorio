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



def cargar_nombres(array_nombres: list) -> bool:
    """
    Carga los nombres y apellidos de los participantes en el array recibido.
    Retorna True si se cargaron correctamente, False si hubo error.
    """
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

def mostrar_calificaciones(matriz_calificaciones:list, participantes:list) -> bool:
    retorno = False
    
    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:
        for i in range(len(participantes)):
            if type(matriz_calificaciones[i]) == list:
                mostrar_calificacion(participantes, matriz_calificaciones, i)
                print("")  
                retorno = True
    else:
        print("Error: datos no válidos.")

    return retorno

def mostrar_calificacion(participantes:list, matriz_calificaciones:list, indice:int) -> None:
    """
    Muestra el nombre, apellido, las calificaciones de los jurados y el promedio.
    """
    nombre_apellido = participantes[indice]

    nombre = ""
    apellido = ""
    espacio_encontrado = False
    for c in nombre_apellido:
        if c == " ":
            espacio_encontrado = True
        elif not espacio_encontrado:
            nombre += c
        else:
            apellido += c

    print(f"Nombre: {nombre}")
    print(f"Apellido: {apellido}")

    # Mostrar notas de los 3 jurados y calcular promedio
    acumulador = 0
    contador = 0

    for j in range(len(matriz_calificaciones[indice])):
        calificacion = matriz_calificaciones[indice][j]
        print(f"Puntuacion Jurado {j + 1} : {calificacion}")
        acumulador = acumulador + calificacion
        contador = contador + 1

    promedio = calcular_promedio(acumulador, contador)
    promedio_redondeado = round(promedio, 2)
    print(f"Promedio de nota: {promedio_redondeado}/10")
    

def calcular_promedio(acumulador:int | float, contador: int,mensaje_error:str = "ERROR") -> float | int | str:
    if contador != 0:
        promedio = acumulador / contador
        
        if promedio == int(promedio):
            promedio = int(promedio)
    else:
        promedio = mensaje_error
        
    return promedio


#FILTROS

def filtrar_participantes_promedio(matriz_calificaciones:list, participantes:list, promedio_minimo:int | float) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:

        print(f"\n Participantes con promedio mayor a {promedio_minimo} \n")

        for fil in range(len(participantes)):
            if type(matriz_calificaciones[fil]) == list:
                acumulador = 0
                contador = 0
                for col in range(len(matriz_calificaciones[fil])):
                    acumulador += matriz_calificaciones[fil][col]
                    contador += 1


                promedio = calcular_promedio(acumulador, contador)

                if promedio > promedio_minimo:
                    mostrar_calificacion(participantes, matriz_calificaciones, fil)
                    print("")
                    retorno = True

        if retorno == False:
            print(f"No hay participantes con promedio mayor a {promedio_minimo}.\n")

    else:
        print("Error: datos no válidos.")

    return retorno

def jurado_mas_estricto(matriz_calificaciones: list) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:

        # guardar promedios de cada jurado
        promedios_jurados = crear_array(3, 0)  #[3,5,6]

        # Recorro columnas (jurados)
        for col in range(len(matriz_calificaciones[0])): 
            acumulador = 0
            contador = 0

            # Recorro filas (participantes)
            for fil in range(len(matriz_calificaciones)):
                acumulador += matriz_calificaciones[fil][col]
                contador += 1


            # Calculo el promedio del jurado
            promedio = calcular_promedio(acumulador, contador)
            promedios_jurados[col] = promedio

        # promedio más bajo
        peor_promedio = promedios_jurados[0]

        for i in range(1, len(promedios_jurados)):
            if promedios_jurados[i] < peor_promedio:
                peor_promedio = promedios_jurados[i]

     
        print("\nJurado(s) más estricto(s):\n")

        for j in range(len(promedios_jurados)):
            if promedios_jurados[j] == peor_promedio:
                print("Jurado", j + 1, "- Promedio:", round(peor_promedio, 2))
                retorno = True

    else:
        print("Error: datos no cargados.")

    return retorno


def mostrar_ganador(matriz_calificaciones: list, participantes: list) -> bool:
    retorno = False

    if type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0 and type(participantes) == list and len(participantes) > 0:

        print("\n Ganador(es) del certamen \n")

        # Calcular promedios de cada participante
        promedios = crear_array(len(participantes), 0)

        for fil in range(len(participantes)):
            acumulador = 0
            contador = 0

            for col in range(len(matriz_calificaciones[fil])):
                acumulador += matriz_calificaciones[fil][col]
                contador += 1

            promedio = calcular_promedio(acumulador, contador)
            promedios[fil] = promedio

        # Encontrar el promedio más alto
        mayor_promedio = promedios[0]
        for i in range(1, len(promedios)):
            if promedios[i] > mayor_promedio:
                mayor_promedio = promedios[i]

        # Contar cuántos empatan
        cantidad_ganadores = 0
        for i in range(len(promedios)):
            if promedios[i] == mayor_promedio:
                cantidad_ganadores += 1

        # Mostrar ganadores
        for i in range(len(promedios)):
            if promedios[i] == mayor_promedio:
                mostrar_calificacion(participantes, matriz_calificaciones, i)
                print("")
                retorno = True

        # Si hay empate
        if cantidad_ganadores > 1:
            print("Hay un empate. Todavía no hay un ganador definitivo.")

    else:
        print("No es posible determinar al ganador: faltan datos.")

    return retorno


def buscar_por_apellido(participantes: list, matriz_calificaciones: list, texto_buscado: str) -> bool:
    retorno = False

    if type(participantes) == list and len(participantes) > 0 and type(matriz_calificaciones) == list and len(matriz_calificaciones) > 0:

        print("\n Resultados de la búsqueda \n")

        texto_buscado = texto_buscado.lower()

        encontre = False

        for i in range(len(participantes)):

            # separo apellido 
            nombre_apellido = participantes[i]
            nombre = ""
            apellido = ""
            espacio_encontrado = False

            for c in nombre_apellido:
                if c == " ":
                    espacio_encontrado = True
                elif not espacio_encontrado:
                    nombre += c
                else:
                    apellido += c.lower()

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
            if coincide == True:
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

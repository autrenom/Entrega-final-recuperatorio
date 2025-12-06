def ingresar_nombre_apellido(mensaje: str) -> str:
    while True:
        nombre_apellido = input(mensaje)

        # espacio
        contador_espacios = 0
        for c in nombre_apellido:
            if c == " ":
                contador_espacios += 1

        if contador_espacios != 1:
            print("Error: debe ingresar solo un nombre y un apellido separados por un espacio.")
            continue 

        nombre_apellido_separados = separar_nombre_apellido(nombre_apellido)
        nombre = nombre_apellido_separados[0]
        apellido = nombre_apellido_separados[1]

        
        if len(nombre) < 3 or len(apellido) < 3:
            print("Error: El nombre y el apellido deben tener al menos 3 letras.")
            continue

        # ni números ni símbolos
        es_valido = True
        for c in nombre_apellido:
            codigo = ord(c)
            if not ((65 <= codigo <= 90) or (97 <= codigo <= 122) or codigo == 32):
                es_valido = False
                break

        if not es_valido:
            print("Error: solo se permiten letras.")
            continue

        return nombre_apellido


def separar_nombre_apellido(nombre_apellido: str) -> list:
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

    return [nombre, apellido]


def ingresar_entero_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Pide un número entero entre 'minimo' y 'maximo',
    validando que solo se ingresen caracteres numéricos.
    """
    while True:
        texto = input(mensaje)

        # validar q se ingreso un numero
        es_numero = True
        for c in texto:
            codigo = ord(c)
            if not (48 <= codigo <= 57):   #0 a 9
                es_numero = False
                break

        if es_numero == False or len(texto) == 0:
            print("Error: debe ingresar un número entero.")
            continue

        numero = int(texto)

        # Validar rango
        if numero < minimo or numero > maximo:
            print(f"Error: el número debe estar entre {minimo} y {maximo}.")
            continue

        return numero

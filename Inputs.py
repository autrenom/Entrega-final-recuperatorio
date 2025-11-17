#funciones de validación e ingreso de datos.


def ingresar_nombre_apellido(mensaje: str) -> str:
    """
    Pide un nombre y apellido, validando:
    - Que tenga un solo espacio
    - Que nombre y apellido tengan al menos 3 letras
    - Que no tenga números ni símbolos
    Devuelve el nombre y apellido válidos como string.
    """
    while True:
        nombre_apellido = input(mensaje)

        # espacio
        contador_espacios = 0
        for c in nombre_apellido:
            if c == " ":
                contador_espacios += 1

        if contador_espacios != 1:
            print("Error: debe ingresar solo un nombre y un apellido separados por un espacio.")
            continue #similar al break, cuando algo está mal → para repetir la carga.

        # Separa nombre y apellido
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

        # Validar longitud mínima
        if len(nombre) < 3 or len(apellido) < 3:
            print("Error: El nombre y el apellido deben tener al menos 3 letras.")
            continue

        # Validar que no haya números ni símbolos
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

def ingresar_entero_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un número entero entre 'minimo' y 'maximo'."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero < minimo or numero > maximo:
                print(f"Error: el número debe estar entre {minimo} y {maximo}.")
                continue
            return numero
        except ValueError:
            print("Error: debe ingresar un número entero.")

def get_string(mensaje, longitud: int, reintentos) -> str|None:
    '''Funcion que solicita al usuario escribir una cadena de caracteres y valida su longitud segun el parametro dado.
    Args:
        Longitud: es la cantudad de caracteres que va a tener la cadena.
        mensaje: es el mensaje que se le envia al usuario con la longitud de la cadena.
    Returns:
        str|None: La cadena de caracteres ingresada por el usuario si es válida, None
    '''
   

    while reintentos > 0:
        cadena = input(f"Por favor, ingrese una cadena de caracteres con un maximo de {longitud}: \n")
        if len(cadena) <= longitud:
            print(f"La cadena ingresada cumple con los requisitos.\nDicha cadena es: {cadena}")
            return cadena
        else:
            reintentos -= 1
            print("Error: La cadena ingresada excede la longitud permitida.")
            continue
    
    print("Se agotaron los reintentos.")
    return None

get_string("Por favor, ingrese una cadena de caracteres: ", 5, 3)
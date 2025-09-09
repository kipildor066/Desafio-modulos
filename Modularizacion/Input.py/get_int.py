def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int|None:

    '''Funcion que solicita un numero entero al usuario dentro de un rango especifico.
    Args:
        mensaje: es el mensaje que se va a imprimir antes de pedirle al usuario el dato por consola.
        mensaje_error: mensaje de error en el caso de que el dato ingresado sea invalido.
        mínimo: valor mínimo admitido (inclusive)
        máximo: valor máximo admitido (inclusive)
        reintentos: cantidad de veces que se volverá a pedir el dato en caso de error
    Returns:
        int|None: El número entero ingresado por el usuario si es válido, None si se agotaron los reintentos.'''
    
    while reintentos > 0:
        
        numero = int(input(mensaje))

        if numero >= minimo and numero <= maximo:
            print(f"El número entero ingresado es: {numero}")
            return numero
        else:
            reintentos -= 1
            print(mensaje_error)
            continue
    print("Se agotaron los reintentos.")
    return None
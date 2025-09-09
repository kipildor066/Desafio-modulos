def get_float(mensaje: str, mensaje_error: str, minimo: float, maximo: float, reintentos: int) -> float|None:
    '''Funcion que solicita un numero con coma flotante al usuario dentro de un rango especifico.
    Args:
        mensaje: es el mensaje que se va a imprimir antes de pedirle al usuario el dato por consola.
        mensaje_error: mensaje de error en el caso de que el dato ingresado sea invalido.
        mínimo: valor mínimo admitido (inclusive)
        máximo: valor máximo admitido (inclusive)
        reintentos: cantidad de veces que se volverá a pedir el dato en caso de error
    Returns:
        int|None: El número ingresado por el usuario si es válido, None si se agotaron los reintentos.'''
    
    while reintentos > 0:
        
        numero = float(input(mensaje))

        if numero >= minimo and numero <= maximo:
            print(f"El número ingresado es: {numero}")
            return numero
        else:
            reintentos -= 1
            print(mensaje_error)
            continue
    print("Se agotaron los reintentos.")
    return None

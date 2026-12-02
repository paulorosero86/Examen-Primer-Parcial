# Programa para calcular el promedio de varios numeros.

def calcular_promedio(numeros):
    """Calcula el promedio de una lista de numeros.

    Args:
        numeros: Lista de numeros que se van a promediar.

    Returns:
        El promedio de los numeros o None si la lista esta vacia.
    """
    if len(numeros) == 0:
        return None

    suma = sum(numeros)
    promedio = suma / len(numeros)
    return promedio


notas = [8, 9, 10, 7]
resultado = calcular_promedio(notas)
print("El promedio es:", resultado)

# este archivo es el punto de entrada para el 
# análisis de requisitos utilizando DCG

# dcg_parser.py

from parser.requisito import parse_requisito


def analizar(texto):

    tokens = texto.lower().split()

    return parse_requisito(tokens) # devuelve un diccionario con la estructura del requisito o None si no es válido

# Función para mostrar el resultado de forma legible
def mostrar_resultado(resultado):

    if resultado is None:

        print("ESTRUCTURA: inválida")
        return

    print("ESTRUCTURA: válida")

    sujeto = resultado["sujeto"]["texto"]

    modalidad = resultado["modalizador"]["texto"]

    accion = resultado["predicado"]["accion"]

    objeto = resultado["predicado"]["objeto"]["texto"]

    print(f"SUJETO: {sujeto}")
    print(f"MODALIDAD: {modalidad}")
    print(f"ACCION: {accion}")
    print(f"OBJETO: {objeto}")

    if "condicion" in resultado:

        condicion = resultado["condicion"]["texto"]

        print(f"CONDICION: {condicion}")
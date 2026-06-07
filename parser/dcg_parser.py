# este archivo es el punto de entrada para el 
# análisis de requisitos utilizando DCG

# dcg_parser.py

from parser.requisito import parse_requisito


def analizar(tokens):
    
    return parse_requisito(tokens)


def mostrar_resultado(resultado):

    if resultado is None:
        print("ESTRUCTURA: inválida")
        return

    print("ESTRUCTURA: válida")

    print(f"SUJETO: {resultado['sujeto']['texto']}")
    print(f"MODALIDAD: {resultado['modalizador']['texto']}")
    print(f"ACCION: {resultado['predicado']['accion']}")

    # objeto seguro
    if "objeto" in resultado["predicado"]:
        print(f"OBJETO: {resultado['predicado']['objeto']['texto']}")

    # condición
    if "condicion" in resultado:
        print(f"CONDICION: {resultado['condicion']['texto']}")

import re

from Gramatica.lexico import validar_lexico
from Gramatica.gramatica import gramatica
from parser.parser_multiderivacion import parse_todos
from parser.requisito import parse_requisito
from parser.dcg_parser import mostrar_resultado
from visualizador import mostrar_arbol

# TOKENIZADOR (DFA simple)

def tokenizar(texto):
    texto = texto.lower()
    texto = re.sub(r"[^\w\sáéíóúñ]", "", texto)
    return texto.split()

# MOSTRAR ÁRBOLES (AMBIGÜEDAD)

def mostrar_arboles(arboles):

    print("\nAMBIGÜEDAD DETECTADA")
    print(f"Se encontraron {len(arboles)} interpretaciones válidas:\n")

    for i, arbol in enumerate(arboles, start=1):
        print(f"\nÁRBOL {i}")
        mostrar_arbol(arbol)

# PIPELINE PRINCIPAL

def procesar(texto):

    print("\n" + "=" * 60)
    print("INPUT:", texto)
    print("=" * 60)

    # 1. TOKENIZACIÓN
    tokens = tokenizar(texto)

    print("TOKENS:", tokens)

    # 2. VALIDACIÓN LÉXICA
    errores = validar_lexico(tokens)

    if errores:

        print("\nERROR LÉXICO")

        for e in errores:

            print(f"- Palabra: '{e['token']}'")
            print(f"  Posición: {e['posicion']}")
            print(f"  Problema: no está definida en el léxico\n")

        print("El requisito no puede ser analizado sintácticamente.\n")
        return
        

    # 3. MULTIDERIVACIÓN (detección de ambigüedad)
    arboles = parse_todos(tokens, gramatica, "R")

    if len(arboles) == 0:

        print("\nESTRUCTURA: inválida")
        print("No se pudo generar ninguna derivación válida")
        return

    if len(arboles) > 1:

        mostrar_arboles(arboles)
        return

    # 4. DCG (solo si NO hay ambigüedad)
    resultado = parse_requisito(tokens)

    # 5. SALIDA FINAL
    mostrar_resultado(resultado)

# MAIN LOOP

if __name__ == "__main__":

    print("\nVALIDADOR ESTRUCTURAL DE REQUISITOS")

    while True:

        texto = input("\nIngrese requisito (o 'salir'): ")

        if texto.lower() in ["salir", "exit", "quit"]:
            break

        procesar(texto)


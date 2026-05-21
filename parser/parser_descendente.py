# Este archivo define la función parse() que implementa un parser recursivo 
# descendente para analizar requisitos escritos en lenguaje natural, utilizando 
# la gramática definida en Gramatica/gramatica.py y la clase Nodo definida en 
# Nodo/nodo.py. La función parse() toma un símbolo, una lista de tokens, una 
# posición inicial y la gramática, y devuelve un nodo del árbol de derivación 
# y la nueva posición después de analizar el símbolo. Si el análisis falla, 
# devuelve None y la posición original
# parser/parser_descendente.py

from parser.nodo import Nodo

def parse(simbolo, tokens, pos, gramatica):

    # Si el símbolo no es un no terminal(ej: R, NP ...), se espera 
    # que sea un terminal(ej: "el", "sistema", "debe" ...)
    if simbolo not in gramatica: # Simbolo terminal

        # Si el token actual coincide con el terminal esperado,
        # se retorna el token y la posición siguiente
        if pos < len(tokens) and tokens[pos] == simbolo: 
            return tokens[pos], pos + 1

        return None, pos

    # Si el símbolo es un no terminal, se prueban todas sus producciones
    for produccion in gramatica[simbolo]:

        nodo_actual = Nodo(simbolo)

        pos_actual = pos

        exito = True

        # Para cada símbolo en la producción, se llama recursivamente a parse()
        for subsimbolo in produccion:

            hijo, pos_actual = parse(
                subsimbolo,
                tokens,
                pos_actual,
                gramatica
            ) # Llamada recursiva para el subsímbolo actual

            # Si la llamada recursiva no tuvo éxito, se marca como 
            # fracaso y se rompe el ciclo
            if hijo is None:
                exito = False
                break
            
            # Si la llamada recursiva tuvo éxito, se agrega el hijo 
            # al nodo actual
            nodo_actual.hijos.append(hijo) 

        # Si se logró derivar toda la producción, se retorna el nodo 
        # actual y la nueva posición
        if exito:
            return nodo_actual, pos_actual

    return None, pos
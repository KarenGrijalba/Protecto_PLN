# Este archivo implementa un parser recursivo descendente con
# multiderivación. A diferencia del parser_descendente.py,
# este parser no se detiene al encontrar la primera derivación
# válida, sino que explora todas las producciones posibles de la
# gramática y devuelve todos los árboles de derivación completos.
# Cada resultado se representa como una tupla: (arbol, posicion_final)
# donde:arbol: raíz del árbol de derivación. - posicion_final: posición 
# alcanzada después del análisis.
#
# parser/parser_multiderivacion.py

from parser.nodo import Nodo


def expandir_produccion(produccion, tokens, pos, gramatica):

    # Caso base:
    # Ya se procesaron todos los símbolos de la producción.
    if len(produccion) == 0:
        return [([], pos)]

    primer_simbolo = produccion[0]
    resto = produccion[1:]

    resultados = []

    # Obtener TODAS las derivaciones del primer símbolo
    derivaciones = parse(
        primer_simbolo,
        tokens,
        pos,
        gramatica
    )

    # Para cada derivación encontrada...
    for hijo, nueva_pos in derivaciones:

        # Expandir el resto de la producción
        resto_derivaciones = expandir_produccion(
            resto,
            tokens,
            nueva_pos,
            gramatica
        )

        # Combinar ambas partes
        for hijos_resto, pos_final in resto_derivaciones:

            resultados.append(
                ([hijo] + hijos_resto, pos_final)
            )

    return resultados


def parse(simbolo, tokens, pos, gramatica):
   
    # TERMINAL
    
    if simbolo not in gramatica:

        if pos < len(tokens) and tokens[pos] == simbolo:

            return [
                (tokens[pos], pos + 1)
            ]

        return []

    # NO TERMINAL
    
    resultados = []

    # Para cada producción del símbolo no terminal, 
    # se obtienen todas las derivaciones posibles
    for produccion in gramatica[simbolo]:

        expansiones = expandir_produccion(
            produccion,
            tokens,
            pos,
            gramatica
        )

        # Para cada combinación de hijos y posición final obtenida, se construye un nodo
        for hijos, pos_final in expansiones:

            nodo = Nodo(simbolo)

            nodo.hijos = hijos

            resultados.append(
                (nodo, pos_final)
            )

    return resultados

# Función auxiliar para obtener solo los árboles completos (que consumen todos los tokens)
def parse_todos(tokens, gramatica, simbolo_inicial="R"):

    resultados = parse( simbolo_inicial, tokens, 0, gramatica)

    arboles = []

    # Filtrar solo aquellos resultados que consumen todos los tokens
    for arbol, pos in resultados:

        if pos == len(tokens):

            arboles.append(arbol)

    return arboles
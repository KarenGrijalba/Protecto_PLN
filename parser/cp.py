# Este archivo se encarga de parsear cláusulas condicionales (CP)
# a partir de una lista de tokens y una posición inicial.
# CP → COND ORACION

# parser/cp.py

from parser.cond import parse_cond
from parser.oracion import parse_oracion

def parse_cp(tokens, pos):

    inicio = pos

    # Se intenta parsear la condición
    cond, pos = parse_cond(tokens, pos)

    if cond is None:
        return None, pos

    # Luego se intenta parsear la oración que sigue a la condición
    oracion, pos = parse_oracion(tokens, pos)

    if oracion is None:
        return None, pos

    # Se concatena el texto completo del CP a partir de 
    # los tokens desde el inicio hasta la posición actual
    texto = " ".join(tokens[inicio:pos])

    cp = {
        "cat": "CP",
        "condicion": cond,
        "oracion": oracion,
        "texto": texto
    }

    return cp, pos
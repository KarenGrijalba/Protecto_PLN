# Este archivo se encarga de analizar sintácticamente un sintagma
# verbal (VP) a partir de una lista de tokens y una posición inicial.
# El objetivo es construir un DAG que represente la estructura del VP,
# incluyendo el verbo y su objeto directo.
#
# Gramática soportada:
# VP → V OBJ

# parser/vp.py

from Gramatica.lexico import lexico
from parser.obj import parse_obj


def parse_vp(tokens, pos):

    # Debe existir al menos un token
    if pos >= len(tokens):
        return None, pos

    palabra_v = tokens[pos]

    # El verbo debe existir en el léxico
    if palabra_v not in lexico:
        return None, pos

    rasgos_v = lexico[palabra_v]

    # Debe ser un verbo
    if rasgos_v["cat"] != "V":
        return None, pos

    # Parsear el objeto directo
    obj, nueva_pos = parse_obj(tokens, pos + 1)

    if obj is None:
        return None, pos

    # Construir el DAG del VP
    vp = {

        "cat": "VP",
        "accion": rasgos_v["accion"],
        "verbo": palabra_v,
        "objeto": obj,
        "texto": f"{palabra_v} {obj['texto']}"

    }

    return vp, nueva_pos
# Este archivo se encarga de analizar sintácticamente un sintagma 
# verbal (VP) a partir de una lista de tokens y una posición inicial. 
# El objetivo es construir un DAG que represente la estructura del VP, 
# incluyendo el verbo y su objeto directo, y verificar que ambos elementos 
# existan en el léxico y tengan las categorías gramaticales correctas.

# semantica/parse_vp.py

from Gramatica.lexico import lexico


def parse_vp(tokens, pos):

    # Debe existir al menos un token
    if pos >= len(tokens):
        return None, pos

    palabra_v = tokens[pos]

    # Debe existir en el léxico
    if palabra_v not in lexico:
        return None, pos

    rasgos_v = lexico[palabra_v]

    # Debe ser un verbo
    if rasgos_v["cat"] != "V":
        return None, pos

    nueva_pos = pos + 1

    # Debe existir objeto
    if nueva_pos >= len(tokens):
        return None, pos

    palabra_obj = tokens[nueva_pos]

    # Debe existir en el léxico
    if palabra_obj not in lexico:
        return None, pos

    rasgos_obj = lexico[palabra_obj]

    if rasgos_obj["cat"] != "N":
        return None, pos

    vp = {

        "cat": "VP",

        "accion": rasgos_v["accion"],

        "verbo": palabra_v,

        "objeto": {
            "texto": palabra_obj,
            "tipo": rasgos_obj["tipo"]
        }
    }

    return vp, nueva_pos + 1
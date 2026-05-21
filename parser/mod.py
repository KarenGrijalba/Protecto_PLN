# semantica/parse_mod.py

from Gramatica.lexico import lexico


def parse_mod(tokens, pos):

    # Debe existir al menos un token
    if pos >= len(tokens):
        return None, pos

    # El token debe existir en el léxico
    palabra = tokens[pos]

    if palabra not in lexico:
        return None, pos

    rasgos = lexico[palabra]

    # Debe ser un MOD
    if rasgos["cat"] != "MOD":
        return None, pos

    mod = {
        "cat": "MOD",
        "texto": palabra
    }

    return mod, pos + 1
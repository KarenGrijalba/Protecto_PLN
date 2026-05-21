# este archivo se encarga de parsear las palabras que 
# son condicionales, como "si", "cuando", etc.

# parser/cond.py

from Gramatica.lexico import lexico

def parse_cond(tokens, pos):

    # Debe existir al menos un token
    if pos >= len(tokens):
        return None, pos

    palabra = tokens[pos]
 
    # El token debe existir en el léxico
    if palabra not in lexico:
        return None, pos

    rasgos = lexico[palabra]

    # El token debe ser una palabra condicional
    if rasgos["cat"] != "COND":
        return None, pos

    return rasgos, pos + 1
# Este archivo se encarga de parsear las frases preposicionales, 
# que consisten en una preposición seguida de un sintagma nominal(NP).

# parser/pp.py

from Gramatica.lexico import lexico
from parser.np import parse_np

def parse_pp(tokens, pos):

    if pos >= len(tokens):
        return None, pos

    palabra = tokens[pos]

    if palabra not in lexico:
        return None, pos

    prep = lexico[palabra]

    # La palabra debe ser una preposición
    if prep["cat"] != "PREP":
        return None, pos

    # Parsear el sintagma nominal que sigue a la preposición
    np, pos = parse_np(tokens, pos + 1)

    if np is None:
        return None, pos

    # Construir el DAG para la frase preposicional
    pp = {
        "cat": "PP",
        "preposicion": palabra,
        "np": np,
        "texto": f"{palabra} {np['texto']}"
    }

    return pp, pos
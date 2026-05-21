# Este archivo se encarga de parsear el objeto directo (OBJ) 
# a partir de una lista de tokens y una posición inicial.
# OBJ → N PP | N N | N

# parser/obj.py

from Gramatica.lexico import lexico
from parser.pp import parse_pp

def parse_obj(tokens, pos):

    if pos >= len(tokens):
        return None, pos

    palabra = tokens[pos]

    if palabra not in lexico:
        return None, pos

    # El token debe ser un sustantivo (N)
    n1 = lexico[palabra]

    if n1["cat"] != "N":
        return None, pos

    nuevo_pos = pos + 1

    # OBJ → N PP

    pp, pos_pp = parse_pp(tokens, nuevo_pos)

    if pp:

        return {
            "cat": "OBJ",
            "nucleo": n1,
            "complemento": pp
        }, pos_pp

    # OBJ → N N

    if nuevo_pos < len(tokens):

        palabra2 = tokens[nuevo_pos]

        # El segundo token debe existir en el léxico
        if palabra2 in lexico:

            n2 = lexico[palabra2]

            # El segundo token debe ser un sustantivo (N)
            if n2["cat"] == "N":

                return {
                    "cat": "OBJ",
                    "nucleo": n1,
                    "modificador": n2
                }, nuevo_pos + 1 

    # OBJ → N
    # Si no hay PP ni N adicional, el objeto es simplemente el sustantivo
    return {
        "cat": "OBJ",
        "nucleo": n1
    }, nuevo_pos
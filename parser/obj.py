# Este archivo se encarga de parsear el objeto directo (OBJ)
# a partir de una lista de tokens y una posición inicial.
# OBJ → NP | NP PP | NP PP ADJ

# parser/obj.py

from parser.np import parse_np
from parser.pp import parse_pp
from Gramatica.lexico import lexico


def parse_obj(tokens, pos):

    np, pos_actual = parse_np(tokens, pos)

    if np is None:
        return None, pos

    obj = {
        "cat": "OBJ",
        "np": np,
        "complemento": None,
        "conjuncion": None,
        "objeto2": None,
        "texto": np["texto"],
        "tipo": np["tipo"]
    }

    # OBJ → NP PP (opcional)

    pp, pos_pp = parse_pp(tokens, pos_actual)

    if pp is not None:

        obj["complemento"] = pp
        obj["texto"] += f" {pp['texto']}"
        pos_actual = pos_pp


    # OBJ → OBJ CONJ OBJ
 
    if pos_actual < len(tokens):

        palabra = tokens[pos_actual]

        if palabra in lexico and lexico[palabra]["cat"] == "CONJ":

            obj2, pos_obj2 = parse_obj(tokens, pos_actual + 1)

            if obj2 is not None:

                obj["conjuncion"] = palabra
                obj["objeto2"] = obj2
                obj["texto"] += f" {palabra} {obj2['texto']}"

                return obj, pos_obj2

    return obj, pos_actual
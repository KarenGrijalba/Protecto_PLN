# Este archivo se encarga de parsear oraciones completas, 
# intentando primero la estructura NP + VP, y si no se 
# encuentra un sujeto, intenta solo el predicado (VP)
# ORACION → NP VP | VP

# parser/oracion.py

from parser.np import parse_np
from parser.vp import parse_vp

def parse_oracion(tokens, pos):

    # Intentamos primero la estructura NP + VP
    np, pos_np = parse_np(tokens, pos)

    if np:

        vp, pos_vp = parse_vp(tokens, pos_np)

        if vp:  

            return {
                "cat": "ORACION",
                "sujeto": np,
                "predicado": vp
            }, pos_vp

    # Si no se encuentra un sujeto, intentamos solo el predicado
    vp, pos_vp = parse_vp(tokens, pos)

    if vp:

        return {
            "cat": "ORACION",
            "predicado": vp
        }, pos_vp

    return None, pos
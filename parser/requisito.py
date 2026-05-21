# Este archivo se encarga de parsear requisitos (R)
# a partir de una lista de tokens y una posición inicial.
# R → NP MOD VP | NP MOD VP CP

# parser/requisito.py

from parser.np import parse_np
from parser.mod import parse_mod
from parser.vp import parse_vp
from parser.cp import parse_cp

def parse_requisito(tokens):

    # Se intenta parsear el sujeto (NP)
    np, pos = parse_np(tokens, 0)

    if np is None:
        return None

    # Luego se intenta parsear el modalizador (MOD)
    mod, pos = parse_mod(tokens, pos)

    if mod is None:
        return None

    # Luego se intenta parsear el predicado (VP)
    vp, pos = parse_vp(tokens, pos)

    if vp is None:
        return None

    # Finalmente se intenta parsear la cláusula condicional (CP)
    cp, pos_cp = parse_cp(tokens, pos)

    if cp:

        if pos_cp != len(tokens):
            return None

        return {
            "cat": "R",
            "sujeto": np,
            "modalizador": mod,
            "predicado": vp,
            "condicion": cp
        }

    if pos != len(tokens):
        return None

    return {
        "cat": "R",
        "sujeto": np,
        "modalizador": mod,
        "predicado": vp
    }
# parser.np.py

from Gramatica.lexico import lexico
from semantica.unificacion import unificar


def aplicar_adj(base, adj):

    r_adj = lexico[adj]

    return unificar(
        {
            "gen": base["gen"],
            "num": base["num"]
        },
        {
            "num": r_adj["num"]
        }
    )


def parse_np(tokens, pos):

    if pos >= len(tokens):
        return None, pos

    # -------------------------
    # NP → DET N (ADJ)
    # -------------------------
    if pos + 1 < len(tokens):

        det = tokens[pos]
        n = tokens[pos + 1]

        if det in lexico and n in lexico:

            r_det = lexico[det]
            r_n = lexico[n]

            if r_det["cat"] == "DET" and r_n["cat"] == "N":

                uni = unificar(
                    {"gen": r_det["gen"], "num": r_det["num"]},
                    {"gen": r_n["gen"], "num": r_n["num"]}
                )

                if uni is not None:

                    np = {
                        "cat": "NP",
                        "gen": uni["gen"],
                        "num": uni["num"],
                        "tipo": r_n["tipo"],
                        "det": det,
                        "n": n,
                        "adjetivo": None,
                        "texto": f"{det} {n}"
                    }

                    pos_actual = pos + 2

                    # ADJ opcional
                    if pos_actual < len(tokens):

                        adj = tokens[pos_actual]

                        if adj in lexico and lexico[adj]["cat"] == "ADJ":

                            uni_adj = aplicar_adj(np, adj)

                            if uni_adj is None:
                                return None, pos

                            np["adjetivo"] = adj
                            np["texto"] += f" {adj}"
                            pos_actual += 1

                    return np, pos_actual

    # -------------------------
    # NP → N (ADJ)
    # -------------------------
    palabra = tokens[pos]

    if palabra not in lexico:
        return None, pos

    r = lexico[palabra]

    if r["cat"] != "N":
        return None, pos

    np = {
        "cat": "NP",
        "gen": r["gen"],
        "num": r["num"],
        "tipo": r["tipo"],
        "n": palabra,
        "adjetivo": None,
        "texto": palabra
    }

    pos_actual = pos + 1

    # ADJ opcional
    if pos_actual < len(tokens):

        adj = tokens[pos_actual]

        if adj in lexico and lexico[adj]["cat"] == "ADJ":

            uni_adj = aplicar_adj(np, adj)

            if uni_adj is None:
                return None, pos

            np["adjetivo"] = adj
            np["texto"] += f" {adj}"
            pos_actual += 1

    return np, pos_actual
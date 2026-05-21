# Este archivo se encarga de analizar sintácticamente un sintagma 
# nominal (NP) a partir de una lista de tokens y una posición inicial. 
# El objetivo es construir un DAG que represente la estructura del NP,
#  incluyendo el determinante y el sustantivo, y verificar que ambos 
# elementos existan en el léxico, tengan las categorías gramaticales 
# correctas y concuerden en género y número.

# semantica/parse_np.py

# semantica/parse_np.py

from Gramatica.lexico import lexico
from semantica.unificacion import unificar


def parse_np(tokens, pos):

    if pos >= len(tokens):
        return None, pos

    # NP -> DET N
    
    if pos + 1 < len(tokens): # Asegura que hay al menos dos tokens disponibles

        palabra_det = tokens[pos]
        palabra_n = tokens[pos + 1]

        # Ambos deben existir en el léxico
        if palabra_det in lexico and palabra_n in lexico:

            rasgos_det = lexico[palabra_det]
            rasgos_n = lexico[palabra_n]

            # Ambos deben tener las categorías gramaticales correctas
            if (rasgos_det["cat"] == "DET" and rasgos_n["cat"] == "N"):

                # Verifica que el género y número del determinante y el sustantivo concuerden
                resultado = unificar(

                    {
                        "gen": rasgos_det["gen"],
                        "num": rasgos_det["num"]
                    },

                    {
                        "gen": rasgos_n["gen"],
                        "num": rasgos_n["num"]
                    }

                ) 

                # Si la unificación es exitosa, construye el DAG para el NP
                if resultado is not None:

                    np = {

                        "cat": "NP",

                        "gen": resultado["gen"],
                        "num": resultado["num"],

                        "tipo": rasgos_n["tipo"],

                        "det": palabra_det,
                        "n": palabra_n,

                        "texto": f"{palabra_det} {palabra_n}"

                    }

                    return np, pos + 2

    
    # NP -> N
    
    palabra = tokens[pos]

    # Debe existir en el léxico
    if palabra not in lexico:
        return None, pos

    rasgos = lexico[palabra]

    # Debe ser un sustantivo
    if rasgos["cat"] != "N":
        return None, pos

    np = {

        "cat": "NP",

        "gen": rasgos["gen"],
        "num": rasgos["num"],

        "tipo": rasgos["tipo"],

        "n": palabra,

        "texto": palabra

    }

    return np, pos + 1
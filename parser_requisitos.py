#  Este archivo define una gramática para analizar requisitos escritos en 
# lenguaje natural, utilizando un parser recursivo descendente. Además, 
# incluye funciones para probar la validez de un requisito y para dibujar 
# el árbol de derivación correspondiente utilizando Matplotlib.

import matplotlib.pyplot as plt

class Nodo:

    # Un nodo del árbol de derivación, que puede ser un no terminal 
    # (con etiqueta y hijos) o un terminal (string).
    def __init__(self, etiqueta, hijos=None):
        self.etiqueta = etiqueta
        self.hijos = hijos if hijos else []

gramatica = {

    "R": [["NP", "MOD", "VP"],["NP", "MOD", "VP", "CP"]],
    "NP": [["DET", "N"],["N"]],
    "VP": [["V", "OBJ"]],
    "OBJ": [["N"],["N", "N"],["N", "PP"],["OBJ", "CONJ", "OBJ"]],
    "PP": [["PREP", "NP"]],
    "CP": [["COND", "ORACION"]],
    "ORACION": [["VP"],["NP", "VP"]],
    "DET": [["el"],["la"],["los"],["las"],["un"],["una"],["unos"],["unas"]],
    "MOD": [["debe"],["puede"],["debe_permitir"]],
    "CONJ": [["y"]],
    "COND": [["si"],["cuando"]],

    "PREP": [["de"],["por"],["en"],["con"],["para"]],

    "N": [
        ["sistema"],["usuario"],["reportes"],["estadísticas"],
        ["archivos"],["ventas"],["clientes"],["productos"],
        ["inventario"],["error"],["compra"],["solicitud"],
        ["stock"],["alerta"],["factura"],["fecha"]
    ],

    "V": [
        ["generar"],["consultar"],["cargar"],["descargar"],
        ["registrar"],["almacenar"],["validar"],["actualizar"],
        ["bloquear"],["enviar"],["completar"],["ocurrir"],
        ["eliminar"]
    ]
}

# Función de análisis sintáctico recursivo descendente
def parse(simbolo, tokens, pos, gramatica):

    # Si el símbolo no es un no terminal(ej: R, NP ...), se espera 
    # que sea un terminal(ej: "el", "sistema", "debe" ...)
    if simbolo not in gramatica: # Simbolo terminal

        # Si el token actual coincide con el terminal esperado,
        # se retorna el token y la posición siguiente
        if pos < len(tokens) and tokens[pos] == simbolo: 
            return tokens[pos], pos + 1

        return None, pos

    # Si el símbolo es un no terminal, se prueban todas sus producciones
    for produccion in gramatica[simbolo]:

        nodo_actual = Nodo(simbolo)

        pos_actual = pos

        exito = True

        # Para cada símbolo en la producción, se llama recursivamente a parse()
        for subsimbolo in produccion:

            hijo, pos_actual = parse(
                subsimbolo,
                tokens,
                pos_actual,
                gramatica
            ) # Llamada recursiva para el subsímbolo actual

            # Si la llamada recursiva no tuvo éxito, se marca como 
            # fracaso y se rompe el ciclo
            if hijo is None:
                exito = False
                break
            
            # Si la llamada recursiva tuvo éxito, se agrega el hijo 
            # al nodo actual
            nodo_actual.hijos.append(hijo) 

        # Si se logró derivar toda la producción, se retorna el nodo 
        # actual y la nueva posición
        if exito:
            return nodo_actual, pos_actual

    return None, pos

# Función para probar un requisito y dibujar su árbol de derivación si es válido
def probar_requisito(texto):

    print("\n" + "=" * 50) # Separador para claridad en la salida
    print("Entrada:", texto) # Mostrar el requisito que se va a probar

    # Tokenizar el requisito dividiéndolo en palabras
    tokens = texto.split() 

    # Llamada al parser para analizar el requisito a partir del símbolo inicial "R"
    arbol, pos_final = parse(
        "R",
        tokens,
        0,
        gramatica
    )

    # Si el parser devuelve un árbol y se han consumido todos 
    # los tokens, el requisito es válido
    if arbol and pos_final == len(tokens):

        print("Resultado: VÁLIDA")

        # Dibujar el árbol de derivación utilizando Matplotlib
        fig, ax = plt.subplots(figsize=(10, 6))

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)

        ax.axis("off")

        dibujar_arbol(
            arbol,
            ax,
            5,
            5.5,
            10
        )

        plt.title("Árbol de derivación")
        plt.show()

    else:
        print("Resultado: INVÁLIDA")

def dibujar_arbol(nodo, ax, x, y, ancho):

    # Si es un terminal (string)
    if not isinstance(nodo, Nodo):

        ax.text(x, y, nodo, ha="center", va="center", fontsize=10, 
                bbox=dict(boxstyle="round", facecolor="lightgreen" ))

        return

    # Si es un no terminal
    ax.text(x, y, nodo.etiqueta, ha="center", va="center", fontsize=10,
            bbox=dict(boxstyle="round", facecolor="lightblue" ) )

    # Si no tiene hijos, termina
    if not nodo.hijos:
        return

    # Número de hijos
    n = len(nodo.hijos)

    # Punto inicial para distribuir hijos
    x_ini = x - ancho / 2

    # Dibujar cada hijo
    for hijo in nodo.hijos:

        ancho_hijo = ancho / n
        x_hijo = x_ini + ancho_hijo / 2
        y_hijo = y - 1

        # Línea padre-hijo
        ax.plot([x, x_hijo], [y - 0.15, y_hijo + 0.15], "k-", lw=1.5)

        # Llamada recursiva
        dibujar_arbol(hijo, ax, x_hijo, y_hijo, ancho_hijo )

        x_ini += ancho_hijo

# hacer prueba
print("Iniciando pruebas...")

#valida
probar_requisito("el sistema debe cargar archivos")
probar_requisito("el usuario puede consultar reportes")
probar_requisito("sistema debe generar reportes")

#invalida
probar_requisito("cargar archivos sistema debe")
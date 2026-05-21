# Este archivo define funciones para visualizar un árbol de derivación utilizando Matplotlib. 
# La función dibujar_arbol() dibuja un nodo y sus hijos recursivamente, mientras que 
# mostrar_arbol() configura la figura y llama a dibujar_arbol() para mostrar el árbol completo.
# visualizador.py


import matplotlib.pyplot as plt
from parser.nodo import Nodo

# Función recursiva para dibujar un nodo y sus hijos
def dibujar_arbol(nodo, ax, x, y, ancho):

    # Si es un terminal
    if not isinstance(nodo, Nodo):

        ax.text(x, y, nodo, ha="center", va="center", fontsize=10, 
                bbox=dict(boxstyle="round", facecolor="lightgreen" )) # Nodo terminal con fondo verde claro

        return

    # Si es un no terminal
    ax.text(x, y, nodo.etiqueta, ha="center", va="center", fontsize=10,
            bbox=dict(boxstyle="round", facecolor="lightblue" ) ) # Nodo no terminal con fondo azul claro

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

# Función para mostrar el árbol completo
def mostrar_arbol(arbol):

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)

    ax.axis("off")

    # llamada a la función recursiva para dibujar el árbol, comenzando desde la raíz
    dibujar_arbol(arbol, ax, 5, 5.5, 10)

    plt.title("Árbol de derivación")
    plt.show()
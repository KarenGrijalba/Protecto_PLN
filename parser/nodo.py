# Este archivo define una clase Nodo que representa un nodo en 
# un árbol de derivación. Cada nodo tiene una etiqueta y una 
# lista de hijos. Esta clase se utiliza en el parser recursivo 
# descendente para construir el árbol de derivación a medida 
# que se analizan los requisitos escritos en lenguaje natural.
# parser/nodo.py

class Nodo:

    def __init__(self, etiqueta, hijos=None):
        self.etiqueta = etiqueta
        self.hijos = hijos if hijos else []
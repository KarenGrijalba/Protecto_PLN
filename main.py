
from gramatica import gramatica
from parser import parse
from visualizador import mostrar_arbol

def probar_requisito(texto):

    print("\n" + "=" * 50)
    print("Entrada:", texto)

    tokens = texto.split()

    arbol, pos_final = parse(
        "R",
        tokens,
        0,
        gramatica
    )

    if arbol and pos_final == len(tokens):

        print("Resultado: VÁLIDA")

        mostrar_arbol(arbol)

    else:
        print("Resultado: INVÁLIDA")

# Pruebas de requisitos
print("Iniciando pruebas...")

# Valida
probar_requisito("el sistema debe cargar archivos")
probar_requisito("el usuario puede consultar reportes")
probar_requisito("sistema debe generar reportes")

# Inválida
probar_requisito("cargar archivos sistema debe")
from main import procesar



# CASOS DE PRUEBA

tests = [

    # VÁLIDOS
    "el sistema debe generar reportes",
    "el usuario puede consultar reportes",
    "el sistema debe cargar archivos",
    "el usuario puede registrar solicitud",
    "El usuario puede eliminar archivos.",

    #PREPOSICION
    "El usuario puede consultar reportes por fecha",
    "El usuario puede buscar productos por categoría.",

    # CONDICIONAL (válido + CP)
    "el sistema debe generar reportes si el usuario consultar reportes",
    "El sistema debe enviar una alerta cuando un error ocurra.",

    # AMBIGUO (si tienes multiderivación activa)
    "el sistema debe generar reportes de ventas mensuales",

    # INVÁLIDOS LÉXICOS
    "el usuario debe actualizar su perfil",
    "el sistema debe procesar datos externos",

    # INVÁLIDOS ESTRUCTURA
    "generar reportes sistema debe",
    "usuario consultar reportes",

]

# EJECUCIÓN

def ejecutar_tests():

    print("\n" + "=" * 70)
    print("TEST DE INTEGRACIÓN - MAIN PIPELINE")
    print("=" * 70)

    for i, texto in enumerate(tests, start=1):

        print("\n" + "-" * 70)
        print(f"TEST {i}")
        print("-" * 70)

        procesar(texto)


ejecutar_tests()
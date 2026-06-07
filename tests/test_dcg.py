from parser.dcg_parser import analizar, mostrar_resultado

# CASOS DE PRUEBA

tests_validos = [
    "el sistema debe cargar archivos",
    "el usuario puede consultar reportes",
    "los usuarios deben registrar compras",
    "el sistema debe generar reportes de ventas",
    "la aplicacion puede validar usuarios",
    "el sistema debe actualizar inventario"
]

tests_invalidos = [
    "cargar archivos sistema",
    "el sistema generar archivos",
    "usuario debe",
    "el sistema puede",
    "el sistema debe xyz archivos",
    "el sistema debe cargar archivo raro",
    "los sistema debe consultar reportes"  # error de concordancia
]

tests_ambiguos = [
    "el sistema debe generar reportes de ventas mensuales",
    "el usuario puede consultar reportes de ventas mensuales"
]


# EJECUTOR


def ejecutar_tests(nombre, tests):

    print("\n" + "=" * 60)
    print(f" {nombre}")
    print("=" * 60)

    for i, texto in enumerate(tests, start=1):

        print("\n------------------------------")
        print(f"TEST {i}: {texto}")

        
        resultado = analizar(texto.lower().split())

        mostrar_resultado(resultado)


ejecutar_tests("CASOS VÁLIDOS", tests_validos)

ejecutar_tests("CASOS INVÁLIDOS", tests_invalidos)

ejecutar_tests("CASOS AMBIGUOS", tests_ambiguos)
# Define un diccionario llamado "lexico" que contiene palabras clave utilizadas 
# en la gramática para analizar requisitos escritos en lenguaje natural. Cada 
# palabra clave se asocia con su categoría gramatical (como determinante, 
# sustantivo, modalidad o verbo) y sus características específicas (como género, 
# número o tipo). Este diccionario se utiliza para identificar y 
# clasificar las palabras durante el proceso de análisis sintáctico.
# Gramatica/lexico.py

lexico = {
    
    # DETERMINANTES

    "el": {
        "cat": "DET",
        "gen": "masc",
        "num": "sing"
    },

    "la": {
        "cat": "DET",
        "gen": "fem",
        "num": "sing"
    },

    "los": {
        "cat": "DET",
        "gen": "masc",
        "num": "plur"
    },

    "las": {
        "cat": "DET",
        "gen": "fem",
        "num": "plur"
    },

    "un": {
        "cat": "DET",
        "gen": "masc",
        "num": "sing"
    },

    "una": {
        "cat": "DET",
        "gen": "fem",
        "num": "sing"
    },

    "unos": {
        "cat": "DET",
        "gen": "masc",
        "num": "plur"
    },

    "unas": {
        "cat": "DET",
        "gen": "fem",
        "num": "plur"
    },
    "su": {
        "cat": "DET", 
        "gen": "pos", 
        "num": "sing"
    },

    # SUSTANTIVOS
    
    "sistema": {
        "cat": "N",
        "tipo": "actor",
        "gen": "masc",
        "num": "sing"
    },

    "usuario": {
        "cat": "N",
        "tipo": "actor",
        "gen": "masc",
        "num": "sing"
    },

    "usuarios": {
        "cat": "N",
        "tipo": "actor",
        "gen": "masc",
        "num": "plur"
    },

    "reportes": {
        "cat": "N",
        "tipo": "documento",
        "gen": "masc",
        "num": "plur"
    },

    "estadísticas": {
        "cat": "N",
        "tipo": "documento",
        "gen": "fem",
        "num": "plur"
    },

    "archivos": {
        "cat": "N",
        "tipo": "recurso",
        "gen": "masc",
        "num": "plur"
    },

    "ventas": {
        "cat": "N",
        "tipo": "dato",
        "gen": "fem",
        "num": "plur"
    },

    "clientes": {
        "cat": "N",
        "tipo": "actor",
        "gen": "masc",
        "num": "plur"
    },

    "productos": {
        "cat": "N",
        "tipo": "recurso",
        "gen": "masc",
        "num": "plur"
    },

    "inventario": {
        "cat": "N",
        "tipo": "recurso",
        "gen": "masc",
        "num": "sing"
    },

    "error": {
        "cat": "N",
        "tipo": "evento",
        "gen": "masc",
        "num": "sing"
    },

    "compra": {
        "cat": "N",
        "tipo": "evento",
        "gen": "fem",
        "num": "sing"
    },

    "compras": {
        "cat": "N",
        "tipo": "evento",
        "gen": "fem",
        "num": "plur"
    },

    "solicitud": {
        "cat": "N",
        "tipo": "evento",
        "gen": "fem",
        "num": "sing"
    },

    "stock": {
        "cat": "N",
        "tipo": "dato",
        "gen": "masc",
        "num": "sing"
    },

    "alerta": {
        "cat": "N",
        "tipo": "evento",
        "gen": "fem",
        "num": "sing"
    },

    "factura": {
        "cat": "N",
        "tipo": "documento",
        "gen": "fem",
        "num": "sing"
    },

    "fecha": {
        "cat": "N",
        "tipo": "dato",
        "gen": "fem",
        "num": "sing"
    },
    
    "historial": {
        "cat": "N",
        "tipo": "documento",
        "gen": "masc",
        "num": "sing"
    },

    "registro": {
        "cat": "N",
        "tipo": "documento",
        "gen": "masc",
        "num": "sing"
    },

    "categoría": {
        "cat": "N", 
        "tipo": "dato", 
        "gen": "fem", 
        "num": "sing"
    },

    "cuenta": {
        "cat": "N", 
        "tipo": "actor", 
        "gen": "fem", 
        "num": "sing"
    },

    "perfil": {
        "cat": "N", 
        "tipo": "actor", 
        "gen": "masc", 
        "num": "sing"
    },

    "datos": {
        "cat": "N", 
        "tipo": "dato", 
        "gen": "masc", 
        "num": "plur"
    },

    # VERBOS
    
    "generar": {
        "cat": "V",
        "accion": "generar"
    },

    "consultar": {
        "cat": "V",
        "accion": "consultar"
    },

    "cargar": {
        "cat": "V",
        "accion": "cargar"
    },

    "descargar": {
        "cat": "V",
        "accion": "descargar"
    },

    "registrar": {
        "cat": "V",
        "accion": "registrar"
    },

    "almacenar": {
        "cat": "V",
        "accion": "almacenar"
    },

    "validar": {
        "cat": "V",
        "accion": "validar"
    },

    "actualizar": {
        "cat": "V",
        "accion": "actualizar"
    },

    "bloquear": {
        "cat": "V",
        "accion": "bloquear"
    },

    "enviar": {
        "cat": "V",
        "accion": "enviar"
    },

    "completar": {
        "cat": "V",
        "accion": "completar"
    },

    "ocurrir": {
        "cat": "V",
        "accion": "ocurrir"
    },

    "eliminar": {
        "cat": "V",
        "accion": "eliminar"
    },

    "visualizar": {
        "cat": "V",
        "accion": "visualizar"
    },

    "notificar": {
        "cat": "V",
        "accion": "notificar"
    },

    "procesar": {
        "cat": "V",
        "accion": "procesar"
    },

    "calcular": {
        "cat": "V",
        "accion": "calcular"
    },

    "buscar": {
        "cat": "V", 
        "accion": "buscar"
    },
        
    "ocurra": {
        "cat": "V", 
        "accion": "ocurrir"
    },

    # MODALIZADORES
   
    "debe": {
        "cat": "MOD"
    },

    "puede": {
        "cat": "MOD"
    },

    "debe_permitir": {
        "cat": "MOD"
    },

    # PREPOSICIONES
    
    "de": {
        "cat": "PREP"
    },

    "por": {
        "cat": "PREP"
    },

    "en": {
        "cat": "PREP"
    },

    "con": {
        "cat": "PREP"
    },

    "para": {
        "cat": "PREP"
    },

    # CONDICIONALES

    "si": {
        "cat": "COND",
        "tipo": "condicional"
    },

    "cuando": {
        "cat": "COND",
        "tipo": "temporal"
    },

    # CONJUNCIONES
    
    "y": {
        "cat": "CONJ"
    },

     # ADJETIVOS

    "mensuales": {
        "cat": "ADJ",
        "num": "plur"
    },

    "diarios": {
        "cat": "ADJ",
        "num": "plur"
    },

    "externos": {
        "cat": "ADJ", 
        "num": "plur"
    },

}

def validar_lexico(tokens):

    errores = []

    for i, token in enumerate(tokens):

        if token not in lexico:

            errores.append({
                "token": token,
                "posicion": i,
                "mensaje": f'La palabra "{token}" no está definida en el léxico.'
            })

    return errores
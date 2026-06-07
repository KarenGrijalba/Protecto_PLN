# Este archivo define una gramática para analizar requisitos escritos en 
# lenguaje natural, utilizando un parser recursivo descendente.
# Gramatica/gramatica.py

gramatica = {

    "R": [["NP", "MOD", "VP"],["NP", "MOD", "VP", "CP"]],
    "NP": [["DET", "N"],["N"],["DET", "N", "ADJ"], ["N", "ADJ"]], 
    "VP": [["V", "OBJ"]],
    "OBJ": [["NP"], ["NP", "PP"], ["NP", "PP", "ADJ"]],
    "PP": [["PREP", "NP"]],
    "CP": [["COND", "ORACION"]],
    "ORACION": [["VP"],["NP", "VP"]],
    "DET": [["el"],["la"],["los"],["las"],["un"],["una"],["unos"],["unas"], ["su"]],
    "MOD": [["debe"],["puede"]],
    "COND": [["si"],["cuando"]],

    "PREP": [["de"],["por"],["en"],["con"],["para"]],

    "N": [
        ["sistema"],["usuario"], ["usuarios"],["reportes"],["estadísticas"],
        ["archivos"],["ventas"],["clientes"],["productos"],
        ["inventario"],["error"],["compra"],["compras"],["solicitud"],
        ["stock"],["alerta"],["factura"],["fecha"], ["historial"], 
        ["registro"], ["categoría"], ["cuenta"], ["perfil"],
        ["datos"]
    ],

    "V": [
        ["generar"],["consultar"],["cargar"],["descargar"],
        ["registrar"],["almacenar"],["validar"],["actualizar"],
        ["bloquear"],["enviar"],["completar"],["ocurrir"],
        ["eliminar"], ["visualizar"],["notificar"],["procesar"],
        ["calcular"], ["buscar"], ["ocurra"], 
    ],

    "ADJ": [
        ["mensuales"],["diarios"], ["externos"]
    ]
}
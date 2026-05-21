# Este archivo define una gramática para analizar requisitos escritos en 
# lenguaje natural, utilizando un parser recursivo descendente.
# Gramatica/gramatica.py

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
        ["eliminar"], ["visualizar"],["notificar"],["procesar"],
        ["calcular"]
    ]
}
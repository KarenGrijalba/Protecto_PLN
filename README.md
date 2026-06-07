# Validador de Requisitos en Lenguaje Natural

Este proyecto implementa un analizador sintáctico y semántico para requisitos escritos en español, enfocado en frases del tipo "el sistema debe ..." o "el usuario puede ...".

## Descripción

El objetivo es validar la estructura de requisitos de software usando:

- Una gramática libre de contexto definida en `Gramatica/gramatica.py`
- Un parser recursivo descendente para análisis sintáctico
- Un parser de multiderivación para detectar ambigüedad
- Un análisis DCG para extraer componentes de la oración
- Un validador léxico que comprueba que cada token exista en el léxico permitido
- Un visualizador que dibuja árboles de derivación con `matplotlib`

## Características

- Valida requisitos con sujeto, modalidad y predicado
- Soporta cláusulas condicionales con `si` y `cuando`
- Detecta ambigüedad cuando hay múltiples derivaciones válidas
- Ofrece un flujo completo de tokenización, validación léxica, análisis sintáctico y salida formateada
- Incluye soporte básico de unificación de estructuras mediante `semantica/unificacion.py`

## Estructura del proyecto

- `main.py` - punto de entrada y pipeline principal
- `visualizador.py` - muestra el árbol de derivación usando `matplotlib`
- `Gramatica/gramatica.py` - definición de la gramática y del vocabulario
- `Gramatica/lexico.py` - validación léxica sobre tokens
- `parser/` - módulos del analizador:
  - `parser_descendente.py` - parser recursivo descendente
  - `parser_multiderivacion.py` - parser que genera todas las derivaciones posibles
  - `dcg_parser.py` - interfaz DCG para análisis de requisitos
  - `requisito.py` - parser específico de requisitos
  - `np.py`, `vp.py`, `cp.py`, `mod.py`, `pp.py`, `obj.py`, `oracion.py` - parsers de categorías
  - `nodo.py` - clase de nodo de árbol
- `semantica/unificacion.py` - operaciones de unificación de DAGs
- `tests/` - scripts de prueba y casos de ejemplo

## Requisitos

- Python 3.8 o superior
- `matplotlib` para visualizar árboles

Instalar dependencias:

```bash
python -m pip install matplotlib
```

## Uso

Ejecutar el validador principal:

```bash
python main.py
```

Luego ingresa un requisito en español y el programa mostrará si es válido o inválido.

### Ejemplos de requisitos válidos

- `el sistema debe generar reportes`
- `el usuario puede consultar reportes`
- `el sistema debe cargar archivos`
- `el usuario puede revisar reportes por fecha`
- `el sistema debe enviar una alerta cuando ocurra error`

### Ejemplos de requisitos inválidos

- `generar reportes sistema debe`
- `usuario consultar reportes`
- `el sistema puede`
- `el sistema debe xyz archivos`

## Tests

Los archivos en `tests/` contienen casos de prueba e integración. Se ejecutan como scripts de Python.

Ejemplo:

```bash
python tests/test_main.py
python tests/test_dcg.py
```

## Extensiones sugeridas

- Agregar un archivo `requirements.txt` con dependencias
- Implementar pruebas unitarias con `pytest`
- Ampliar la gramática con más verbos, sustantivos y adjetivos
- Mejorar el analizador semántico para manejar concordancia de número y persona

## Notas

- El sistema actualmente usa un vocabulario limitado definido en `Gramatica/gramatica.py`
- El flujo completo valida sintaxis y estructura, pero no genera una especificación formal completa

---

Desarrollado como proyecto de procesamiento de lenguaje natural para análisis de requisitos en español.

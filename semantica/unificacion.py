

# semantica/unificacion.py


def unificar(dag1, dag2):

    resultado = dict(dag1) # Crear una copia de dag1 para no modificar el original

    # Recorremos cada rasgo del segundo DAG para irlo incorporando.
    for rasgo, valor in dag2.items():

        if rasgo in resultado:

            # Si el rasgo ya existe en resultado y ambos valores son DAGs, unificarlos recursivamente
            if (isinstance(resultado[rasgo], dict) and isinstance(valor, dict)):
                
                sub = unificar(resultado[rasgo], valor)

                # Si la unificación recursiva falla, se retorna None
                if sub is None:
                    return None

                resultado[rasgo] = sub

            # Si el rasgo ya existe en resultado pero no es un DAG, verificar que los valores coincidan
            elif resultado[rasgo] != valor:

                return None

        # Si el rasgo no existe en resultado, agregarlo con su valor
        else:
            resultado[rasgo] = valor

    return resultado
# Archivo: blog/validaciones.py
# Reglas logicas del sistema: validacion de la estructura de un post.
# Importa datos de blog.datos (y datos.py no importa nada de aca: no hay import circular).

from blog.datos import claves_obligatorias, estados_post


def validar_post(post):
    """Valida la estructura de un post.
    RETORNA una tupla (es_valido, errores): True/False y la lista de TODOS los problemas encontrados."""
    # Regla 1: el post debe ser un diccionario (si no lo es, no se puede revisar nada mas).
    if not isinstance(post, dict):
        return False, ["el post no es un diccionario"]

    errores = []

    # Regla 2: deben existir todas las claves obligatorias (se chequea con "in").
    for clave in claves_obligatorias:
        if clave not in post:
            errores.append(f'falta la clave "{clave}"')

    # Reglas 3 y 4: titulo y contenido deben ser textos no vacios (solo si la clave existe).
    for clave in ("titulo", "contenido"):
        if clave in post:
            valor = post[clave]
            if not isinstance(valor, str) or valor.strip() == "":
                errores.append(f'"{clave}" esta vacio o no es un texto')

    # Reglas 5 y 6: el autor debe ser un diccionario y tener la clave "nombre".
    if "autor" in post:
        autor = post["autor"]
        if not isinstance(autor, dict):
            errores.append('"autor" no es un diccionario')
        elif "nombre" not in autor:
            errores.append('el autor no tiene la clave "nombre"')

    # Regla 7: tags debe ser una lista, y cada tag debe ser un texto.
    if "tags" in post:
        tags = post["tags"]
        if not isinstance(tags, list):
            errores.append('"tags" no es una lista')
        else:
            for tag in tags:
                if not isinstance(tag, str):
                    errores.append(f"el tag {tag!r} no es un texto")

    # Regla 8: el estado debe ser uno de los definidos en estados_post.
    if "estado" in post and post["estado"] not in estados_post:
        errores.append(f'estado invalido (permitidos: {", ".join(estados_post)})')

    # Es valido solo si no se encontro ningun error.
    return len(errores) == 0, errores

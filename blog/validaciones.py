# Archivo: blog/validaciones.py
# Reglas logicas del sistema: que valores son correctos para cada dato de un post.
# Son funciones chicas que reciben un valor y RETORNAN True/False o una lista de errores.
# Este modulo no importa nada de los otros modulos (asi no hay imports circulares).

# Tupla con los estados posibles de un post (datos fijos, no cambian).
ESTADOS_POST = ("borrador", "publicado", "archivado")


def texto_valido(valor):
    """RETORNA True si el valor es un texto que no esta vacio (ignorando espacios)."""
    return isinstance(valor, str) and valor.strip() != ""


def errores_de_tags(tags):
    """RETORNA la lista de problemas de los tags (vacia si estan bien).
    Los tags deben ser una lista de textos no vacios."""
    if not isinstance(tags, list):
        return ['"tags" no es una lista']
    errores = []
    if len(tags) == 0:
        errores.append("el post no tiene tags")
    for tag in tags:
        if not texto_valido(tag):
            errores.append(f"el tag {tag!r} no es un texto valido")
    return errores


def estado_valido(estado):
    """RETORNA True si el estado es uno de los definidos en ESTADOS_POST."""
    return estado in ESTADOS_POST

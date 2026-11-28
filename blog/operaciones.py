# Archivo: blog/operaciones.py
# Funciones principales del blog: listar, buscar, filtrar y validar todos los posts.
# Todas reciben la lista de posts POR PARAMETRO (no usan variables globales).
# Este modulo no usa input(): pedir datos al usuario es tarea de blog/menu.py.

from blog.validaciones import validar_post


# Funciones auxiliares

def obtener_nombre_autor(post):
    """Devuelve el nombre del autor del post, o un texto de aviso si no se puede obtener."""
    if not isinstance(post, dict):
        return "(autor desconocido)"
    autor = post.get("autor")  # .get() evita KeyError si falta la clave
    if isinstance(autor, dict):
        return autor.get("nombre", "(autor sin nombre)")
    return "(autor desconocido)"


def obtener_titulo(post):
    """Devuelve el titulo del post como texto, o None si no existe o no es un texto."""
    if isinstance(post, dict):
        titulo = post.get("titulo")
        if isinstance(titulo, str) and titulo.strip() != "":
            return titulo
    return None


def formatear_post(post):
    """Devuelve una linea de texto con titulo, autor y estado del post."""
    titulo = obtener_titulo(post) or "(sin titulo)"
    estado = post.get("estado", "(sin estado)") if isinstance(post, dict) else "(sin estado)"
    return f"{titulo} | Autor: {obtener_nombre_autor(post)} | Estado: {estado}"


# Funciones principales

def listar_posts(lista):
    """Opcion 1: muestra cada post con su titulo, el nombre del autor y el estado."""
    if len(lista) == 0:
        print("No hay posts para mostrar.")
        return
    print("Posts disponibles:")
    for numero, post in enumerate(lista, start=1):
        print(f"{numero}. {formatear_post(post)}")


def buscar_por_titulo(lista, termino):
    """RETORNA la lista de posts cuyo titulo contiene el termino (sin importar mayusculas)."""
    termino = termino.strip().lower()
    resultados = []
    for post in lista:
        titulo = obtener_titulo(post)
        if titulo is not None and termino in titulo.lower():
            resultados.append(post)
    return resultados


def filtrar_por_tag(lista, tag):
    """RETORNA la lista de posts que tienen el tag indicado (sin importar mayusculas)."""
    tag = tag.strip().lower()  # se convierte una sola vez, antes del bucle
    resultados = []
    for post in lista:
        # Solo se usa "tags" si el post es un diccionario y tags es realmente una lista.
        tags_post = post.get("tags") if isinstance(post, dict) else None
        if not isinstance(tags_post, list):
            continue
        for tag_post in tags_post:
            if isinstance(tag_post, str) and tag_post.lower() == tag:
                resultados.append(post)
                break  # ya coincidio, no hace falta revisar los demas tags
    return resultados


def mostrar_resultados(resultados, mensaje_vacio):
    """Muestra una lista de posts encontrados, o un mensaje claro si no hay ninguno."""
    if len(resultados) == 0:
        print(mensaje_vacio)
        return
    for post in resultados:
        print(f"- {formatear_post(post)}")
    print(f"Total: {len(resultados)} resultado(s).")


def validar_todos(lista):
    """Opcion 4: valida cada post de la lista y muestra cuales son validos y cuales no."""
    if len(lista) == 0:
        print("No hay posts para validar.")
        return
    print("Validacion de posts:")
    for numero, post in enumerate(lista, start=1):
        es_valido, errores = validar_post(post)
        if es_valido:
            print(f"Post {numero}: valido")
        else:
            # "; ".join() une todos los errores del post en una sola linea.
            print(f"Post {numero}: error - " + "; ".join(errores))

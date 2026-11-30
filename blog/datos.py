# Archivo: blog/datos.py
# Persistencia: carga y guardado de los posts en el archivo posts.json.
# - cargar_posts(): lee el JSON (lista de diccionarios) y lo convierte en objetos Post.
# - guardar_posts(): convierte los objetos del Blog a diccionarios y los escribe en el JSON.
# Si algo sale mal, se muestra un mensaje claro y el programa sigue funcionando.

import json
import os

from blog.modelos import Post

# Ruta de posts.json: en la carpeta raiz del proyecto (la carpeta padre de blog/).
# Asi el archivo se encuentra aunque el programa se ejecute desde otra carpeta.
CARPETA_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_POSTS = os.path.join(CARPETA_PROYECTO, "posts.json")


def cargar_posts(ruta=RUTA_POSTS):
    """Lee el archivo JSON y RETORNA una lista de objetos Post.
    Si el archivo no existe, esta vacio o es invalido, avisa y RETORNA una lista vacia."""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        print(f"Aviso: no existe el archivo {os.path.basename(ruta)}. Se empieza con un blog vacio.")
        print("Se va a crear al guardar (opcion 6).")
        return []
    except OSError as error:
        print(f"Error: no se pudo leer {os.path.basename(ruta)} ({error}). Se empieza con un blog vacio.")
        return []

    if contenido.strip() == "":
        print(f"Aviso: el archivo {os.path.basename(ruta)} esta vacio. Se empieza con un blog vacio.")
        return []

    try:
        datos = json.loads(contenido)  # texto JSON -> lista de diccionarios
    except json.JSONDecodeError as error:
        print(f"Error: {os.path.basename(ruta)} no tiene un JSON valido (linea {error.lineno}).")
        print("Se empieza con un blog vacio. Ojo: si guardas, el archivo se reemplaza.")
        return []

    if not isinstance(datos, list):
        print(f"Error: {os.path.basename(ruta)} deberia tener una lista de posts. Se empieza con un blog vacio.")
        return []

    # Cada diccionario se convierte en un objeto Post. Los incompletos se saltean con aviso.
    posts = []
    for numero, datos_post in enumerate(datos, start=1):
        try:
            posts.append(Post.desde_diccionario(datos_post))
        except ValueError as error:
            print(f"Aviso: el post {numero} del archivo no se cargo: {error}.")
    print(f"Se cargaron {len(posts)} post(s) desde {os.path.basename(ruta)}.")
    return posts


def guardar_posts(blog, ruta=RUTA_POSTS):
    """Convierte los posts del blog a diccionarios y los guarda en el archivo JSON.
    RETORNA True si se guardo bien, False si hubo un error."""
    try:
        lista = blog.a_lista_de_diccionarios()  # objetos -> diccionarios
        # Primero se arma el texto JSON completo: si algo no se puede convertir,
        # el error salta ACA, antes de abrir (y vaciar) el archivo.
        texto = json.dumps(lista, ensure_ascii=False, indent=4)
    except TypeError as error:
        print(f"Error: no se pudo convertir los posts a JSON ({error}). No se guardo nada.")
        return False

    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(texto + "\n")
    except OSError as error:
        print(f"Error: no se pudo escribir {os.path.basename(ruta)} ({error}).")
        return False

    print(f"Se guardaron {len(lista)} post(s) en {os.path.basename(ruta)}.")
    return True

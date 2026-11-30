# Archivo: blog/operaciones.py
# Una funcion por cada opcion del menu. Cada una recibe el objeto Blog por parametro,
# pide los datos y muestra los resultados con blog/menu.py, y llama a los METODOS del Blog.
# La logica (buscar, filtrar, crear, validar) esta en las clases de blog/modelos.py.

from blog.menu import pedir_texto, pedir_texto_obligatorio, mostrar_resultados
from blog.modelos import Autor
from blog.validaciones import ESTADOS_POST


def ver_posts(blog):
    """Opcion 1: muestra titulo, autor y estado de cada post."""
    lineas = blog.listar_posts()
    if len(lineas) == 0:
        print("No hay posts para mostrar.")
        return
    print("Posts disponibles:")
    for linea in lineas:
        print(linea)


def buscar_posts(blog):
    """Opcion 2: pide un termino (no vacio) y busca por titulo."""
    termino = pedir_texto("Buscar por titulo: ")
    if termino == "":
        print("La busqueda no puede estar vacia.")
        return
    print(f"Resultados para '{termino}':")
    mostrar_resultados(blog.buscar_por_titulo(termino), "No se encontraron posts con ese titulo.")


def filtrar_posts(blog):
    """Opcion 3: pide un tag (no vacio) y filtra los posts."""
    tag = pedir_texto("Filtrar por tag: ")
    if tag == "":
        print("El tag no puede estar vacio.")
        return
    print(f"Posts con el tag '{tag}':")
    mostrar_resultados(blog.filtrar_por_tag(tag), "No hay posts con ese tag.")


def crear_post(blog):
    """Opcion 4: pide los datos, crea un objeto Post y lo agrega al blog."""
    print("Nuevo post (los campos no pueden quedar vacios).")
    titulo = pedir_texto_obligatorio("Titulo: ", "el titulo")
    contenido = pedir_texto_obligatorio("Contenido: ", "el contenido")

    # Si el autor ya existe en el blog se reutiliza ese objeto Autor; si no, se crea uno nuevo.
    nombre = pedir_texto_obligatorio("Nombre del autor: ", "el nombre del autor")
    autor = blog.buscar_autor(nombre)
    if autor is None:
        bio = pedir_texto("Bio del autor (opcional): ")
        autor = Autor(nombre, bio)

    texto_tags = pedir_texto_obligatorio("Tags separados por coma (ej: Python, IA): ", "los tags")
    # split(",") separa el texto en una lista; se quitan espacios y los tags vacios.
    tags = [tag.strip() for tag in texto_tags.split(",") if tag.strip() != ""]

    # El estado se pide hasta que sea uno de los permitidos (Enter = borrador).
    while True:
        estado = pedir_texto(f"Estado ({', '.join(ESTADOS_POST)}) [Enter = borrador]: ").lower()
        if estado == "":
            estado = "borrador"
        if estado in ESTADOS_POST:
            break
        print(f"Error: el estado tiene que ser uno de estos: {', '.join(ESTADOS_POST)}.")

    post, errores = blog.crear_post(titulo, contenido, autor, tags, estado)
    if post is None:
        print("No se creo el post: " + "; ".join(errores))
        return
    print(f"Post creado con id {post.id}: {post}")
    print("Recorda guardar (opcion 6) para que quede en posts.json.")


def validar_posts(blog):
    """Opcion 5: muestra si cada post es valido o que errores tiene."""
    resultados = blog.validar_posts()
    if len(resultados) == 0:
        print("No hay posts para validar.")
        return
    print("Validacion de posts:")
    for post, errores in resultados:
        if errores:
            print(f"Post {post.id}: error - " + "; ".join(errores))
        else:
            print(f"Post {post.id}: valido")

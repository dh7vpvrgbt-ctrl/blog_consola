# Archivo: blog/menu.py
# Capa de interfaz: todo lo que interactua con el usuario por teclado (input())
# y la forma de mostrar listas de resultados estan en este modulo.

OPCION_SALIR = 7


def mostrar_menu():
    """Muestra el menu y RETORNA la opcion elegida (int), o None si no ingreso un numero."""
    print()
    print("--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")
    try:
        # int() lanza ValueError si el usuario escribe texto en vez de un numero.
        return int(input("Elegi una opcion: ").strip())
    except ValueError:
        print(f"Error: tenes que ingresar un numero (1 a {OPCION_SALIR}), no texto.")
        return None


def pedir_texto(mensaje):
    """Pide un texto al usuario y lo RETORNA sin espacios al principio ni al final."""
    return input(mensaje).strip()


def pedir_texto_obligatorio(mensaje, nombre_campo):
    """Pide un texto hasta que el usuario escriba algo (no acepta campos vacios)."""
    while True:
        texto = pedir_texto(mensaje)
        if texto != "":
            return texto
        print(f"Error: {nombre_campo} no puede quedar vacio. Intenta de nuevo.")


def mostrar_resultados(resultados, mensaje_vacio):
    """Muestra una lista de posts encontrados, o un mensaje claro si no hay ninguno."""
    if len(resultados) == 0:
        print(mensaje_vacio)
        return
    for post in resultados:
        print(f"- {post}")  # print usa el metodo __str__ de Post
    print(f"Total: {len(resultados)} resultado(s).")

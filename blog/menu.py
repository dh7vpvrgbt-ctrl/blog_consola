# Archivo: blog/menu.py
# Todo lo que interactua con el usuario por teclado (input()) esta en este modulo.


def mostrar_menu():
    """Muestra el menu y RETORNA la opcion elegida (int), o None si no ingreso un numero."""
    print()
    print("--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Validar posts")
    print("5. Salir")
    try:
        # int() lanza ValueError si el usuario escribe texto en vez de un numero.
        return int(input("Elegi una opcion: ").strip())
    except ValueError:
        print("Error: tenes que ingresar un numero (1 a 5), no texto.")
        return None


def pedir_texto(mensaje):
    """Pide un texto al usuario y lo RETORNA sin espacios al principio ni al final."""
    return input(mensaje).strip()

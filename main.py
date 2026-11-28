# Archivo: main.py
# Preentrega 5: Blog por consola organizado en modulos y paquetes.
# Este archivo solo COORDINA: importa datos y funciones del paquete blog
# y llama a cada una segun la opcion elegida en el menu.
# Se ejecuta desde la carpeta raiz del proyecto con: python main.py

from blog.datos import posts
from blog.menu import mostrar_menu, pedir_texto
from blog.operaciones import (
    listar_posts,
    buscar_por_titulo,
    filtrar_por_tag,
    mostrar_resultados,
    validar_todos,
)


def ejecutar_busqueda(lista):
    """Opcion 2: pide un termino (no vacio), busca y muestra los resultados."""
    termino = pedir_texto("Buscar por titulo: ")
    if termino == "":
        print("La busqueda no puede estar vacia.")
        return
    print(f"Resultados para '{termino}':")
    mostrar_resultados(buscar_por_titulo(lista, termino), "No se encontraron posts con ese titulo.")


def ejecutar_filtro(lista):
    """Opcion 3: pide un tag (no vacio), filtra y muestra los resultados."""
    tag = pedir_texto("Filtrar por tag: ")
    if tag == "":
        print("El tag no puede estar vacio.")
        return
    print(f"Posts con el tag '{tag}':")
    mostrar_resultados(filtrar_por_tag(lista, tag), "No hay posts con ese tag.")


def main():
    """Bucle principal del programa: muestra el menu hasta que el usuario elige Salir."""
    while True:
        opcion = mostrar_menu()

        if opcion is None:
            # El usuario escribio texto: ya se aviso en mostrar_menu(), se vuelve al menu.
            continue
        elif opcion == 1:
            listar_posts(posts)
        elif opcion == 2:
            ejecutar_busqueda(posts)
        elif opcion == 3:
            ejecutar_filtro(posts)
        elif opcion == 4:
            validar_todos(posts)
        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break  # corta el bucle y termina el programa
        else:
            print("Opcion invalida, elegi un numero entre 1 y 5.")


if __name__ == "__main__":
    main()

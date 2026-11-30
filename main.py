# Archivo: main.py
# Preentrega 6: Blog por consola con POO y persistencia JSON.
# Este archivo solo COORDINA: carga los posts desde posts.json, crea el objeto Blog,
# muestra el menu y llama a la funcion de cada opcion.
# Se ejecuta desde la carpeta raiz del proyecto con: python main.py

from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu, OPCION_SALIR
from blog.modelos import Blog
from blog.operaciones import ver_posts, buscar_posts, filtrar_posts, crear_post, validar_posts


def main():
    """Carga los datos, crea el Blog y muestra el menu hasta que el usuario elige Salir."""
    blog = Blog(cargar_posts())  # lista de objetos Post -> instancia de Blog

    while True:
        opcion = mostrar_menu()

        if opcion is None:
            # El usuario escribio texto: ya se aviso en mostrar_menu(), se vuelve al menu.
            continue
        elif opcion == 1:
            ver_posts(blog)
        elif opcion == 2:
            buscar_posts(blog)
        elif opcion == 3:
            filtrar_posts(blog)
        elif opcion == 4:
            crear_post(blog)
        elif opcion == 5:
            validar_posts(blog)
        elif opcion == 6:
            guardar_posts(blog)
        elif opcion == OPCION_SALIR:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break  # corta el bucle y termina el programa
        else:
            print(f"Opcion invalida, elegi un numero entre 1 y {OPCION_SALIR}.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: se sale sin mostrar un error largo.
        print("\nPrograma interrumpido. Los cambios sin guardar se perdieron.")

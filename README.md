# Blog por consola (modulos y paquetes)

Preentrega 5 del curso de Python de Coderhouse (Diplomatura en IA).

Sistema de blog que funciona por consola. Permite ver los posts cargados en memoria, buscarlos por titulo, filtrarlos por tag y validar que su estructura sea correcta. Es el mismo sistema de las preentregas anteriores, ahora organizado en varios archivos dentro de un paquete.

## Requisitos

- Python 3 (no usa librerias externas).

## Como ejecutarlo

Desde la carpeta raiz del proyecto (donde esta `main.py`):

```bash
python main.py
```

En macOS puede ser `python3 main.py`. El archivo que se ejecuta es siempre `main.py`; si se corre desde otra carpeta aparecen errores de importacion.

## Menu

```
--- MENU DEL BLOG ---
1. Ver todos los posts
2. Buscar por titulo
3. Filtrar por tag
4. Validar posts
5. Salir
```

1. **Ver todos los posts:** muestra titulo, autor y estado de cada post.
2. **Buscar por titulo:** pide un termino y muestra los posts cuyo titulo lo contiene (total o parcialmente), sin importar mayusculas.
3. **Filtrar por tag:** pide un tag y muestra los posts que lo tienen, sin importar mayusculas.
4. **Validar posts:** revisa cada post y muestra si es valido o que errores tiene. Los posts 4 y 5 tienen errores a proposito, para probar la validacion.
5. **Salir:** muestra un mensaje de despedida y termina el programa.

## Estructura del proyecto

```
blog_consola/
├── main.py
├── README.md
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── operaciones.py
    └── validaciones.py
```

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Archivo principal. Importa del paquete `blog`, muestra el menu en un bucle y llama a la funcion de cada opcion. La ejecucion esta protegida con `if __name__ == "__main__":`. |
| `blog/__init__.py` | Archivo vacio que hace que Python reconozca la carpeta `blog/` como un paquete. |
| `blog/datos.py` | Datos base: `perfil_autor`, `estados_post`, `etiquetas_blog`, `claves_obligatorias` y la lista `posts`. El autor de cada post es un diccionario anidado. |
| `blog/menu.py` | Interaccion con el usuario: `mostrar_menu()` y `pedir_texto()`. Es el unico modulo que usa `input()`. |
| `blog/operaciones.py` | Funciones del blog: `listar_posts`, `buscar_por_titulo`, `filtrar_por_tag`, `mostrar_resultados` y `validar_todos`. Reciben la lista de posts por parametro. |
| `blog/validaciones.py` | Reglas logicas: `validar_post(post)` revisa que el post sea un diccionario, que tenga las claves obligatorias, que titulo y contenido no esten vacios, que el autor sea un diccionario con nombre, que los tags sean una lista de textos y que el estado sea valido. |

## Como se conectan los modulos

Los imports van en una sola direccion, para evitar imports circulares:

```
main.py  ->  blog.datos, blog.menu, blog.operaciones
blog.operaciones  ->  blog.validaciones  ->  blog.datos
```

`datos.py` y `menu.py` no importan nada de otros modulos.

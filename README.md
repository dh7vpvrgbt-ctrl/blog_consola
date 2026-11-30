# Blog por consola (POO + persistencia JSON)

Preentrega 6 del curso de Python de Coderhouse (Diplomatura en IA).

Sistema de blog que funciona por consola. Permite ver los posts, buscarlos por titulo, filtrarlos por tag, crear posts nuevos, validar que sus datos sean correctos y guardarlos en un archivo `posts.json`, para que sigan estando la proxima vez que se abre el programa.

Es el mismo proyecto de la preentrega anterior (modulos y paquetes), ahora refactorizado a **Programacion Orientada a Objetos** y con **persistencia en JSON**.

## Requisitos

- Python 3.10 o superior (probado con Python 3.13).
- No usa librerias externas: solo modulos que vienen con Python (`json`, `os` y, para las pruebas, `unittest`).

## Como ejecutarlo

Desde la carpeta raiz del proyecto (donde esta `main.py`):

```bash
python main.py
```

En macOS puede ser `python3 main.py`.

## Menu

```
--- MENU DEL BLOG ---
1. Ver todos los posts
2. Buscar por titulo
3. Filtrar por tag
4. Crear nuevo post
5. Validar posts
6. Guardar posts en JSON
7. Salir
```

1. **Ver todos los posts:** muestra titulo, autor y estado de cada post.
2. **Buscar por titulo:** muestra los posts cuyo titulo contiene el texto buscado, sin importar mayusculas.
3. **Filtrar por tag:** muestra los posts que tienen ese tag, sin importar mayusculas.
4. **Crear nuevo post:** pide titulo, contenido, autor, tags (separados por coma) y estado. No acepta campos vacios: vuelve a preguntar. Si el autor ya existe en el blog, se reutiliza ese mismo objeto `Autor`.
5. **Validar posts:** muestra si cada post es valido o que errores tiene. En `posts.json` los posts 4 y 5 tienen errores a proposito, para probar la validacion.
6. **Guardar posts en JSON:** guarda todos los posts actuales en `posts.json`.
7. **Salir:** muestra un mensaje de despedida y termina. **No guarda automaticamente**: para no perder los cambios hay que usar la opcion 6 antes.

## Estructura del proyecto

```
blog_consola/
├── main.py
├── README.md
├── posts.json
├── blog/
│   ├── __init__.py
│   ├── datos.py
│   ├── menu.py
│   ├── modelos.py
│   ├── operaciones.py
│   └── validaciones.py
└── tests/
    ├── __init__.py
    └── test_blog.py
```

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Punto de entrada. Carga los posts, crea la instancia de `Blog`, muestra el menu y llama a la funcion de cada opcion. Protegido con `if __name__ == "__main__":`. |
| `posts.json` | Archivo donde se guardan los posts (lista de diccionarios). |
| `blog/__init__.py` | Archivo vacio que hace que Python reconozca `blog/` como un paquete. |
| `blog/modelos.py` | **Nuevo.** Clases `Autor`, `Post` y `Blog`. |
| `blog/datos.py` | **Cambiado.** Antes tenia los datos escritos en el codigo; ahora carga y guarda `posts.json` (`cargar_posts` y `guardar_posts`). |
| `blog/menu.py` | Capa de interfaz: `mostrar_menu`, `pedir_texto`, `pedir_texto_obligatorio` y `mostrar_resultados`. Es el unico modulo que usa `input()`. |
| `blog/operaciones.py` | Una funcion por opcion del menu. Cada una recibe el objeto `Blog`, pide los datos y llama a sus metodos. |
| `blog/validaciones.py` | Reglas de validacion: `ESTADOS_POST`, `texto_valido`, `errores_de_tags` y `estado_valido`. |
| `tests/test_blog.py` | **Nuevo.** Pruebas automaticas de busqueda, filtro, validacion, creacion y persistencia en JSON. |

## Clases principales (`blog/modelos.py`)

### `Autor`
Representa a una persona autora.
- Atributos: `nombre`, `bio`, `especialidad`, `redes_sociales`.
- `a_diccionario()`: devuelve el autor como diccionario.
- `Autor.desde_diccionario(datos)`: crea un `Autor` a partir de un diccionario (da error claro si falta `nombre`).

### `Post`
Representa una publicacion.
- Atributos: `id`, `titulo`, `contenido`, `autor`, `tags`, `estado`.
- `autor` es una **instancia de `Autor`**, no un texto (composicion: un post *tiene* un autor).
- `a_diccionario()`: devuelve el post como diccionario, con el autor tambien convertido a diccionario.
- `Post.desde_diccionario(datos)`: crea un `Post` (y su `Autor`) a partir de un diccionario. Si faltan claves, avisa cuales.
- `validar()`: devuelve la lista de errores del post (vacia si esta bien).
- `tiene_tag(tag)`: dice si el post tiene ese tag.
- `__str__()`: texto que se ve al hacer `print(post)`: titulo, autor y estado.

### `Blog`
Centraliza la logica del sistema. Su atributo `posts` es una **lista de objetos `Post`**.
- `agregar_post(post)`, `obtener_posts()`, `listar_posts()`
- `buscar_por_titulo(termino)` y `filtrar_por_tag(tag)` (ignoran mayusculas)
- `crear_post(titulo, contenido, autor, tags, estado)`: crea el `Post`, lo valida y lo agrega
- `validar_posts()`, `buscar_autor(nombre)`, `siguiente_id()`
- `a_lista_de_diccionarios()`: convierte todos los posts a diccionarios para guardarlos

## Como se carga y se guarda la informacion

JSON no puede guardar objetos de Python, solo listas, diccionarios, textos, numeros y booleanos. Por eso hay una conversion en cada sentido:

```
CARGAR (al iniciar)
posts.json --json.loads--> lista de diccionarios --Post.desde_diccionario--> objetos Post --> Blog

GUARDAR (opcion 6)
Blog --a_lista_de_diccionarios / a_diccionario--> lista de diccionarios --json.dumps--> posts.json
```

1. Al iniciar, `main.py` llama a `cargar_posts()` (en `blog/datos.py`), que lee el archivo y convierte cada diccionario en un objeto `Post` con su objeto `Autor`.
2. Con esa lista de objetos se crea `Blog(...)`. Desde ahi, el menu trabaja **solo con objetos**.
3. Al guardar, `guardar_posts(blog)` pide al blog sus posts como diccionarios y los escribe en `posts.json` (con `indent=4` para que sea legible).

## Manejo de errores

| Situacion | Que hace el programa |
|---|---|
| `posts.json` no existe | Avisa y empieza con el blog vacio. El archivo se crea al guardar. |
| `posts.json` esta vacio | Avisa y empieza con el blog vacio. |
| `posts.json` tiene JSON invalido o no es una lista | Avisa (con el numero de linea del error) y empieza con el blog vacio. |
| Un post del archivo esta incompleto (faltan claves, autor sin nombre, no es diccionario) | Lo saltea, avisa que claves faltan y carga el resto. |
| Opcion del menu invalida (texto o numero fuera de rango) | Muestra un error y vuelve al menu. |
| Campo vacio al crear un post | Muestra un error y vuelve a preguntar. |
| Estado invalido al crear un post | Muestra los estados permitidos y vuelve a preguntar. |
| Se intenta guardar algo que no se puede convertir (por ejemplo, un post cuyo autor no es un objeto `Autor`) | Muestra el error y **no toca el archivo**: el JSON se arma completo antes de abrir `posts.json`. |
| Se intenta agregar al blog algo que no es un `Post` | `Blog.agregar_post` lanza un `TypeError` con un mensaje claro. |
| Ctrl+C o fin de la entrada | Sale con un mensaje, sin mostrar un error largo. |

## Pruebas

### Pruebas automaticas

Desde la carpeta raiz del proyecto:

```bash
python3 -m unittest -v
```

Usan `unittest`, que viene con Python, asi que no hay que instalar nada. Si tenes `pytest` instalado, `pytest` tambien las corre. Las pruebas trabajan en una carpeta temporal: no leen ni cambian el `posts.json` real.

Que se prueba (16 pruebas):
- `buscar_por_titulo` y `filtrar_por_tag`: ignoran mayusculas y devuelven una lista vacia si no hay coincidencias.
- `Post.validar` y `Blog.crear_post`: un post valido no tiene errores, uno con datos vacios si, y un post invalido no se agrega al blog.
- Persistencia: guardar y volver a cargar (el autor vuelve a ser un objeto `Autor`), JSON inexistente, vacio o invalido, post incompleto y que un error al convertir no pise el archivo.

### Casos limite probados a mano

Ejecutando `python3 main.py`:

| Entrada | Resultado esperado |
|---|---|
| Opcion `2` y Enter sin escribir nada | "La busqueda no puede estar vacia." y vuelve al menu. |
| Opcion `2` con `python` | Encuentra los posts con "Python" en el titulo (ignora mayusculas). |
| Opcion `3` con un tag que no existe (`cocina`) | "No hay posts con ese tag." |
| Opcion `3` y Enter sin escribir nada | "El tag no puede estar vacio." |
| Opcion `9` o `0` | "Opcion invalida, elegi un numero entre 1 y 7." |
| Texto en el menu (`hola`) | "Error: tenes que ingresar un numero (1 a 7), no texto." |
| Opcion `4` dejando un campo vacio | Avisa y vuelve a preguntar ese campo. |
| Opcion `6`, salir con `7` y volver a abrir | El post creado sigue estando (se cargo desde `posts.json`). |

## Que cambio respecto a la preentrega anterior

- Se agrego `blog/modelos.py` con las clases `Autor`, `Post` y `Blog`. Los posts ya no son diccionarios dentro del programa: son objetos.
- El autor de cada post paso de ser un diccionario a ser un objeto `Autor`.
- La logica de listar, buscar, filtrar y validar paso de funciones sueltas a **metodos** de `Blog` y `Post`.
- `blog/datos.py` ya no tiene los datos escritos en el codigo: ahora los carga de `posts.json` y los guarda ahi.
- Nuevas opciones en el menu: **Crear nuevo post** y **Guardar posts en JSON** (el menu paso de 5 a 7 opciones).
- `blog/operaciones.py` ahora tiene una funcion por opcion del menu que usa el objeto `Blog`; `main.py` quedo solo como coordinador.
- `blog/validaciones.py` ahora tiene reglas chicas que usa `Post.validar()`, y guarda los estados permitidos.
- `mostrar_resultados` paso de `operaciones.py` a `menu.py`, junto con el resto de la interfaz (sugerencia de la devolucion de la preentrega anterior).
- Se agregaron pruebas automaticas en `tests/` y una tabla de casos limite.

## Como se conectan los modulos

Los imports van en una sola direccion, para evitar imports circulares:

```
main.py  ->  blog.datos, blog.menu, blog.modelos, blog.operaciones
blog.operaciones  ->  blog.menu, blog.modelos, blog.validaciones
blog.datos  ->  blog.modelos  ->  blog.validaciones
```

`blog/menu.py` y `blog/validaciones.py` no importan nada de otros modulos.

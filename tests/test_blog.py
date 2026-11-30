# Archivo: tests/test_blog.py
# Pruebas automaticas del blog. Usan unittest, que viene con Python (no hay que instalar nada).
# Se corren desde la carpeta raiz del proyecto con:  python3 -m unittest -v
# (Si tenes pytest instalado, "pytest" tambien las encuentra y las corre.)
#
# Cada prueba arma sus propios datos: no lee ni modifica el posts.json real.

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from blog.datos import cargar_posts, guardar_posts
from blog.modelos import Autor, Post, Blog


def blog_de_ejemplo():
    """RETORNA un Blog con 3 posts validos para usar en las pruebas."""
    ana = Autor("Ana", "Estudiante de Medicina")
    luis = Autor("Luis")
    return Blog([
        Post(1, "Introduccion a Python", "Contenido 1", ana, ["Python", "Basico"], "publicado"),
        Post(2, "Virus y bacterias", "Contenido 2", luis, ["Medicina"], "borrador"),
        Post(3, "Python y JSON", "Contenido 3", ana, ["python", "JSON"], "publicado"),
    ])


def sin_mensajes(funcion, *argumentos):
    """Ejecuta la funcion sin mostrar sus print() en pantalla y RETORNA lo que devuelve."""
    with redirect_stdout(io.StringIO()):
        return funcion(*argumentos)


class TestBuscarYFiltrar(unittest.TestCase):
    """Busqueda por titulo y filtro por tag (opciones 2 y 3 del menu)."""

    def setUp(self):
        # setUp se ejecuta antes de CADA prueba: cada una arranca con un blog nuevo.
        self.blog = blog_de_ejemplo()

    def test_buscar_ignora_mayusculas(self):
        ids = [post.id for post in self.blog.buscar_por_titulo("PYTHON")]
        self.assertEqual(ids, [1, 3])

    def test_buscar_sin_resultados(self):
        self.assertEqual(self.blog.buscar_por_titulo("Django"), [])

    def test_filtrar_ignora_mayusculas(self):
        ids = [post.id for post in self.blog.filtrar_por_tag("python")]
        self.assertEqual(ids, [1, 3])  # "Python" y "python" cuentan igual

    def test_filtrar_tag_inexistente(self):
        self.assertEqual(self.blog.filtrar_por_tag("cocina"), [])


class TestValidarYCrear(unittest.TestCase):
    """Validacion de posts y creacion de posts nuevos (opciones 4 y 5)."""

    def test_post_valido_no_tiene_errores(self):
        post = Post(1, "Titulo", "Contenido", Autor("Ana"), ["IA"], "publicado")
        self.assertEqual(post.validar(), [])

    def test_post_con_datos_vacios_tiene_errores(self):
        post = Post(1, "", "Contenido", Autor("Ana"), [], "inventado")
        errores = post.validar()
        self.assertEqual(len(errores), 3)  # titulo vacio, sin tags y estado invalido

    def test_crear_post_le_da_el_siguiente_id(self):
        blog = blog_de_ejemplo()
        post, errores = blog.crear_post("Nuevo", "Texto", Autor("Ana"), ["IA"])
        self.assertEqual(errores, [])
        self.assertEqual(post.id, 4)
        self.assertEqual(len(blog.obtener_posts()), 4)

    def test_crear_post_invalido_no_lo_agrega(self):
        blog = blog_de_ejemplo()
        post, errores = blog.crear_post("", "Texto", Autor("Ana"), ["IA"])
        self.assertIsNone(post)
        self.assertNotEqual(errores, [])
        self.assertEqual(len(blog.obtener_posts()), 3)

    def test_blog_solo_acepta_objetos_post(self):
        with self.assertRaises(TypeError):
            Blog().agregar_post({"titulo": "un diccionario no es un Post"})


class TestPersistenciaJSON(unittest.TestCase):
    """Guardar y cargar posts.json. Se usa una carpeta temporal, no el archivo real."""

    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = os.path.join(self.carpeta.name, "posts.json")

    def tearDown(self):
        # tearDown se ejecuta despues de CADA prueba: borra la carpeta temporal.
        self.carpeta.cleanup()

    def escribir(self, texto):
        with open(self.ruta, "w", encoding="utf-8") as archivo:
            archivo.write(texto)

    def test_guardar_y_volver_a_cargar(self):
        # Es la prueba de "cerrar y volver a abrir el programa".
        self.assertTrue(sin_mensajes(guardar_posts, blog_de_ejemplo(), self.ruta))
        posts = sin_mensajes(cargar_posts, self.ruta)
        self.assertEqual([post.titulo for post in posts],
                         ["Introduccion a Python", "Virus y bacterias", "Python y JSON"])
        # Al cargar, el autor vuelve a ser un objeto Autor, no un diccionario.
        self.assertIsInstance(posts[0].autor, Autor)
        self.assertEqual(posts[0].autor.nombre, "Ana")

    def test_el_json_guarda_diccionarios(self):
        sin_mensajes(guardar_posts, blog_de_ejemplo(), self.ruta)
        with open(self.ruta, encoding="utf-8") as archivo:
            datos = json.load(archivo)
        self.assertIsInstance(datos, list)
        self.assertEqual(datos[0]["autor"]["nombre"], "Ana")

    def test_archivo_inexistente_da_blog_vacio(self):
        self.assertEqual(sin_mensajes(cargar_posts, self.ruta), [])

    def test_archivo_vacio_da_blog_vacio(self):
        self.escribir("")
        self.assertEqual(sin_mensajes(cargar_posts, self.ruta), [])

    def test_json_invalido_da_blog_vacio(self):
        self.escribir("[{ esto no es JSON")
        self.assertEqual(sin_mensajes(cargar_posts, self.ruta), [])

    def test_post_incompleto_se_saltea(self):
        completo = Post(1, "Titulo", "Texto", Autor("Ana"), ["IA"], "publicado").a_diccionario()
        incompleto = {"id": 2, "titulo": "Sin autor"}
        self.escribir(json.dumps([completo, incompleto]))
        posts = sin_mensajes(cargar_posts, self.ruta)
        self.assertEqual([post.id for post in posts], [1])

    def test_si_falla_la_conversion_no_pisa_el_archivo(self):
        self.escribir("[]")
        blog = Blog([Post(1, "Titulo", "Texto", "Ana", ["IA"], "publicado")])  # autor como texto
        self.assertFalse(sin_mensajes(guardar_posts, blog, self.ruta))
        with open(self.ruta, encoding="utf-8") as archivo:
            self.assertEqual(archivo.read(), "[]")


if __name__ == "__main__":
    unittest.main()

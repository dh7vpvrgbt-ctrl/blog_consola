# Archivo: blog/modelos.py
# Clases principales del sistema: Autor, Post y Blog.
# - Autor: los datos de una persona autora.
# - Post: una publicacion. Su atributo "autor" es un OBJETO Autor (composicion).
# - Blog: guarda la lista de objetos Post y tiene los metodos para trabajar con ella.
#
# Como JSON no puede guardar objetos, cada clase sabe:
# - convertirse a diccionario (metodo a_diccionario), y
# - reconstruirse desde un diccionario (metodo de clase desde_diccionario).

from blog.validaciones import ESTADOS_POST, texto_valido, errores_de_tags, estado_valido


class Autor:
    """Representa a una persona autora del blog."""

    def __init__(self, nombre, bio="", especialidad="", redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        # Si no se pasa una lista, se crea una nueva (no se usa [] como valor por defecto,
        # porque esa misma lista quedaria compartida entre todos los autores).
        self.redes_sociales = redes_sociales if redes_sociales is not None else []

    def a_diccionario(self):
        """RETORNA el autor como diccionario (listo para guardar en JSON)."""
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales,
        }

    @classmethod
    def desde_diccionario(cls, datos):
        """Crea y RETORNA un objeto Autor a partir de un diccionario.
        Lanza ValueError si el diccionario no sirve (no es dict o le falta "nombre").
        @classmethod: se llama desde la clase (Autor.desde_diccionario(...)), sin tener
        un objeto antes; "cls" es la clase Autor."""
        if not isinstance(datos, dict):
            raise ValueError("el autor no es un diccionario")
        if "nombre" not in datos:
            raise ValueError('al autor le falta la clave "nombre"')
        # .get() da un valor por defecto para los datos opcionales.
        return cls(
            datos["nombre"],
            datos.get("bio", ""),
            datos.get("especialidad", ""),
            datos.get("redes_sociales", []),
        )

    def __str__(self):
        """Texto que se muestra al hacer print(autor)."""
        return self.nombre


class Post:
    """Representa una publicacion del blog. El autor es un objeto Autor, no un texto."""

    # Claves que debe tener un diccionario para poder reconstruir un Post.
    CLAVES_OBLIGATORIAS = ("id", "titulo", "contenido", "autor", "tags", "estado")

    def __init__(self, id, titulo, contenido, autor, tags, estado="borrador"):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor  # instancia de Autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        """RETORNA el post como diccionario. El autor tambien se convierte a diccionario.
        Lanza TypeError si el autor no es un objeto Autor (no se podria guardar)."""
        if not isinstance(self.autor, Autor):
            raise TypeError(f"el autor del post {self.id} no es un objeto Autor")
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado,
        }

    @classmethod
    def desde_diccionario(cls, datos):
        """Crea y RETORNA un objeto Post (con su objeto Autor) a partir de un diccionario.
        Lanza ValueError si el diccionario esta incompleto."""
        if not isinstance(datos, dict):
            raise ValueError("el post no es un diccionario")
        faltantes = [clave for clave in cls.CLAVES_OBLIGATORIAS if clave not in datos]
        if faltantes:
            raise ValueError("faltan las claves: " + ", ".join(faltantes))
        autor = Autor.desde_diccionario(datos["autor"])  # el autor se reconstruye como objeto
        return cls(datos["id"], datos["titulo"], datos["contenido"], autor, datos["tags"], datos["estado"])

    def validar(self):
        """RETORNA la lista de errores del post (vacia si el post es valido)."""
        errores = []
        if not texto_valido(self.titulo):
            errores.append('"titulo" esta vacio o no es un texto')
        if not texto_valido(self.contenido):
            errores.append('"contenido" esta vacio o no es un texto')
        if not isinstance(self.autor, Autor):
            errores.append('"autor" no es un objeto Autor')
        elif not texto_valido(self.autor.nombre):
            errores.append("el autor no tiene nombre")
        errores.extend(errores_de_tags(self.tags))  # extend agrega todos los de la otra lista
        if not estado_valido(self.estado):
            errores.append(f'estado invalido (permitidos: {", ".join(ESTADOS_POST)})')
        return errores

    def tiene_tag(self, tag):
        """RETORNA True si el post tiene ese tag (sin importar mayusculas).
        El parametro tag ya tiene que venir en minusculas."""
        if not isinstance(self.tags, list):
            return False
        for tag_post in self.tags:
            if isinstance(tag_post, str) and tag_post.lower() == tag:
                return True
        return False

    def __str__(self):
        """Texto que se muestra al hacer print(post): titulo, autor y estado."""
        titulo = self.titulo if texto_valido(self.titulo) else "(sin titulo)"
        autor = self.autor.nombre if isinstance(self.autor, Autor) else "(autor desconocido)"
        return f"{titulo} | Autor: {autor} | Estado: {self.estado}"


class Blog:
    """Centraliza la logica del blog: guarda la lista de objetos Post y trabaja con ella."""

    def __init__(self, posts=None):
        self.posts = []  # lista de objetos Post
        if posts is not None:
            for post in posts:
                self.agregar_post(post)

    def agregar_post(self, post):
        """Agrega un objeto Post a la lista. Lanza TypeError si no es un Post."""
        if not isinstance(post, Post):
            raise TypeError("solo se pueden agregar objetos Post al blog")
        self.posts.append(post)

    def obtener_posts(self):
        """RETORNA todos los posts cargados (una copia de la lista)."""
        return list(self.posts)

    def listar_posts(self):
        """RETORNA una lista de lineas de texto, una por post: titulo, autor y estado."""
        return [f"{numero}. {post}" for numero, post in enumerate(self.posts, start=1)]

    def buscar_por_titulo(self, termino):
        """RETORNA los posts cuyo titulo contiene el termino (sin importar mayusculas)."""
        termino = termino.strip().lower()  # se convierte una sola vez, antes del bucle
        resultados = []
        for post in self.posts:
            if texto_valido(post.titulo) and termino in post.titulo.lower():
                resultados.append(post)
        return resultados

    def filtrar_por_tag(self, tag):
        """RETORNA los posts que tienen el tag indicado (sin importar mayusculas)."""
        tag = tag.strip().lower()  # se convierte una sola vez, antes del bucle
        return [post for post in self.posts if post.tiene_tag(tag)]

    def buscar_autor(self, nombre):
        """RETORNA el objeto Autor con ese nombre si ya existe en el blog, o None."""
        nombre = nombre.strip().lower()
        for post in self.posts:
            if isinstance(post.autor, Autor) and str(post.autor.nombre).lower() == nombre:
                return post.autor
        return None

    def siguiente_id(self):
        """RETORNA el proximo id libre (el mayor id numerico + 1)."""
        ids = [post.id for post in self.posts if isinstance(post.id, int)]
        return max(ids) + 1 if ids else 1

    def crear_post(self, titulo, contenido, autor, tags, estado="borrador"):
        """Crea un objeto Post nuevo, lo valida y, si esta bien, lo agrega al blog.
        RETORNA una tupla (post, errores): el Post creado y [] si salio bien,
        o None y la lista de errores si no se pudo crear."""
        post = Post(self.siguiente_id(), titulo, contenido, autor, tags, estado)
        errores = post.validar()
        if errores:
            return None, errores
        self.agregar_post(post)
        return post, []

    def validar_posts(self):
        """RETORNA una lista de tuplas (post, errores), una por cada post del blog."""
        return [(post, post.validar()) for post in self.posts]

    def a_lista_de_diccionarios(self):
        """RETORNA todos los posts convertidos a diccionarios (para guardar en JSON)."""
        return [post.a_diccionario() for post in self.posts]

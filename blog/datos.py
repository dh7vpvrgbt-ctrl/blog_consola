# Archivo: blog/datos.py
# Estructuras de datos base del blog (vienen de las preentregas anteriores).
# Este modulo NO importa nada de los otros modulos: solo guarda datos.

# Diccionario con el perfil del autor.
perfil_autor = {
    "nombre": "Jeronimo",
    "bio": "Crack idolo bestia titan",
    "especialidad": "Estudiante",
    "redes_sociales": ["@crackdecrack", "@titan2"]
}

# Tupla con los estados posibles de un post (datos fijos, no cambian).
estados_post = ("borrador", "publicado", "archivado")

# Set con las etiquetas unicas del blog ("Python" repetido se guarda una vez).
etiquetas_blog = {
    "Python", "IA", "Medicina",
    "Diccionarios", "Principiantes", "Automatizacion",
    "Python"
}

# Claves que todo post debe tener como minimo.
claves_obligatorias = ("id", "titulo", "contenido", "autor", "tags", "estado")

# Lista de posts: cada post es un diccionario.
# La clave "autor" reutiliza el diccionario perfil_autor (no es un texto).
# Los posts 4 y 5 tienen datos incorrectos A PROPOSITO, para probar la validacion.
posts = [
    {
        "id": 1,
        "titulo": "Mis primeros pasos con Python en la Diplomatura en IA",
        "contenido": "Cuento como instale Python y escribi mis primeros scripts.",
        "autor": perfil_autor,
        "tags": ["Python", "Principiantes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Como se usa la inteligencia artificial en medicina",
        "contenido": "Un repaso de usos de la IA en salud y de sus limites.",
        "autor": perfil_autor,
        "tags": ["IA", "Medicina"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando datos clinicos ficticios con diccionarios",
        "contenido": "Ejemplo de como guardar datos inventados de pacientes en diccionarios.",
        "autor": perfil_autor,
        "tags": ["Python", "Diccionarios", "Medicina"],
        "estado": "archivado"
    },
    {
        # Incorrecto: falta la clave "contenido" y "tags" es un texto (no una lista).
        "id": 4,
        "titulo": "Automatizando tareas aburridas con Python",
        "autor": perfil_autor,
        "tags": "Python, Automatizacion",
        "estado": "borrador"
    },
    {
        # Incorrecto: titulo vacio, un tag que no es texto y estado que no esta en estados_post.
        "id": 5,
        "titulo": "   ",
        "contenido": "Post de prueba con titulo vacio.",
        "autor": perfil_autor,
        "tags": ["IA", 2026],
        "estado": "pendiente"
    }
]

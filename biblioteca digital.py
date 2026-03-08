# Clase Libro
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.info = (titulo, autor)  # Tupla
        self.categoria = categoria
        self.isbn = isbn

    def mostrar(self):
        return f"Título: {self.info[0]}, Autor: {self.info[1]}, Categoría: {self.categoria}, ISBN: {self.isbn}"


# Clase Usuario
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)

    def mostrar_libros(self):
        if not self.libros_prestados:
            print("No tiene libros prestados.")
        else:
            for libro in self.libros_prestados:
                print(libro.mostrar())


# Clase Biblioteca
class Biblioteca:
    def __init__(self):
        self.libros = {}  # Diccionario ISBN -> Libro
        self.usuarios = {}
        self.ids_usuarios = set()  # Conjunto

    # Añadir libro
    def añadir_libro(self, libro):
        self.libros[libro.isbn] = libro
        print("Libro añadido correctamente.")

    # Quitar libro
    def quitar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado.")

    # Registrar usuario
    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids_usuarios:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print("Usuario registrado.")
        else:
            print("ID de usuario ya existe.")

    # Eliminar usuario
    def eliminar_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print("Usuario eliminado.")

    # Prestar libro
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios and isbn in self.libros:
            usuario = self.usuarios[id_usuario]
            libro = self.libros[isbn]
            usuario.prestar_libro(libro)
            print("Libro prestado correctamente.")

    # Devolver libro
    def devolver_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios and isbn in self.libros:
            usuario = self.usuarios[id_usuario]
            libro = self.libros[isbn]
            usuario.devolver_libro(libro)
            print("Libro devuelto.")

    # Buscar libro
    def buscar_libro(self, texto):
        for libro in self.libros.values():
            if texto.lower() in libro.info[0].lower() or texto.lower() in libro.info[1].lower() or texto.lower() in libro.categoria.lower():
                print(libro.mostrar())

    # Listar libros prestados
    def listar_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            self.usuarios[id_usuario].mostrar_libros()


# --------- PRUEBA DEL SISTEMA ---------

biblioteca = Biblioteca()

# Crear libros
libro1 = Libro("Python Básico", "Juan Pérez", "Programación", "111")
libro2 = Libro("POO en Python", "Ana López", "Programación", "222")

biblioteca.añadir_libro(libro1)
biblioteca.añadir_libro(libro2)

# Crear usuario
usuario1 = Usuario("Carlos", "U01")
biblioteca.registrar_usuario(usuario1)

# Prestar libro
biblioteca.prestar_libro("U01", "111")

# Mostrar libros prestados
biblioteca.listar_prestados("U01")

# Devolver libro
biblioteca.devolver_libro("U01", "111")
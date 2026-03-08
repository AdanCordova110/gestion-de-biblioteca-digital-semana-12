 📚 Sistema de Gestión de Biblioteca Digital

 📖 Descripción

Este proyecto consiste en el desarrollo de un Sistema de Gestión de Biblioteca Digital implementado en Python utilizando Programación Orientada a Objetos (POO).

El sistema permite administrar libros, usuarios y préstamos dentro de una biblioteca digital. Además, utiliza diferentes **estructuras de datos de Python** como listas, diccionarios, conjuntos y tuplas para gestionar la información de manera eficiente.



 🎯 Objetivo

Desarrollar un sistema que permita:

* Administrar los libros disponibles en la biblioteca.
* Registrar usuarios.
* Gestionar el préstamo y devolución de libros.
* Realizar búsquedas dentro del catálogo.



 🧩 Tecnologías utilizadas

* Python
* Programación Orientada a Objetos (POO)
* Visual Studio Code
* Git y GitHub

---

 🏗️ Estructura del sistema

El sistema está compuesto por tres clases principales:

 📘 Clase Libro

Representa un libro dentro de la biblioteca.

Atributos:

* Título
* Autor
* Categoría
* ISBN

Se utiliza una tupla para almacenar el título y el autor ya que no cambian una vez creado el libro.



 👤 Clase Usuario

Representa a un usuario registrado en la biblioteca.

Atributos:

* Nombre
* ID de usuario
* Lista de libros prestados

Se utiliza una lista para almacenar los libros que el usuario tiene prestados.



 🏛️ Clase Biblioteca

Gestiona todo el sistema.

Funciones principales:

* Añadir libros
* Eliminar libros
* Registrar usuarios
* Eliminar usuarios
* Prestar libros
* Devolver libros
* Buscar libros
* Listar libros prestados

Se utilizan diferentes estructuras de datos:

Diccionario: para almacenar libros usando el ISBN como clave.
Conjunto: para asegurar que los IDs de usuarios sean únicos.



 ⚙️ Funcionalidades

El sistema permite realizar las siguientes operaciones:

✔ Añadir libros a la biblioteca
✔ Eliminar libros del catálogo
✔ Registrar nuevos usuarios
✔ Eliminar usuarios existentes
✔ Prestar libros a usuarios
✔ Devolver libros
✔ Buscar libros por título, autor o categoría
✔ Mostrar los libros prestados por un usuario



 ▶️ Cómo ejecutar el programa

1. Clonar el repositorio:

bash
git clone URL_DEL_REPOSITORIO


2. Entrar a la carpeta del proyecto:

bash
cd biblioteca_digital


3. Ejecutar el programa:

bash
python biblioteca.py




 📂 Estructura del proyecto


biblioteca_digital

 biblioteca.py
 README.md

 👨‍💻 Autor

Paul
Estudiante – Universidad Estatal Amazónica

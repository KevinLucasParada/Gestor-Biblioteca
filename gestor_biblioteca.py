import os

class Libro:
    def __init__(self, titulo, autor, anio, estado="Disponible"):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.estado = estado

    def __str__(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Estado: {self.estado}"

    def marcar_prestado(self):
        if self.estado == "Prestado":
            raise Exception("El libro ya está prestado")
        self.estado = "Prestado"

    def devolver(self):
        if self.estado == "Disponible":
            raise Exception("El libro no está prestado")
        self.estado = "Disponible"


class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, estado="Disponible"):
        super().__init__(titulo, autor, anio, estado)
        self.formato = formato

    def __str__(self):
        return f"{super().__str__()}, Formato: {self.formato}"


class Biblioteca:
    def __init__(self, archivo="biblioteca.txt"):
        self.libros = []
        self.archivo = archivo
        self.cargar_libros()

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def eliminar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                self.libros.remove(libro)
                return
        raise Exception("Libro no encontrado")

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_libros(self):
        return [str(libro) for libro in self.libros]

    def guardar_libros(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            for libro in self.libros:
                linea = f"{libro.__class__.__name__}|{libro.titulo}|{libro.autor}|{libro.anio}|{libro.estado}"
                if isinstance(libro, LibroDigital):
                    linea += f"|{libro.formato}"
                f.write(linea + "\n")

    def cargar_libros(self):
        if not os.path.exists(self.archivo):
            return
        with open(self.archivo, "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split("|")
                if datos[0] == "Libro":
                    self.libros.append(Libro(*datos[1:5]))
                elif datos[0] == "LibroDigital":
                    self.libros.append(LibroDigital(*datos[1:6]))


def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n--- Gestor de Biblioteca ---")
        print("1. Agregar libro")
        print("2. Eliminar libro")
        print("3. Ver todos los libros")
        print("4. Buscar libro")
        print("5. Marcar libro como prestado")
        print("6. Devolver libro")
        print("7. Salir")
        opcion = input("Elige una opción: ")

        try:
            if opcion == "1":
                tipo = input("¿Es un libro digital? (s/n): ")
                titulo = input("Título: ")
                autor = input("Autor: ")
                anio = input("Año: ")
                if tipo.lower() == "s":
                    formato = input("Formato (PDF, ePub): ")
                    libro = LibroDigital(titulo, autor, anio, formato)
                else:
                    libro = Libro(titulo, autor, anio)
                biblioteca.agregar_libro(libro)

            elif opcion == "2":
                titulo = input("Título del libro a eliminar: ")
                biblioteca.eliminar_libro(titulo)

            elif opcion == "3":
                print("\n".join(biblioteca.listar_libros()))

            elif opcion == "4":
                titulo = input("Título del libro a buscar: ")
                libro = biblioteca.buscar_libro(titulo)
                print(libro if libro else "Libro no encontrado.")

            elif opcion == "5":
                titulo = input("Título del libro: ")
                libro = biblioteca.buscar_libro(titulo)
                if libro:
                    libro.marcar_prestado()

            elif opcion == "6":
                titulo = input("Título del libro: ")
                libro = biblioteca.buscar_libro(titulo)
                if libro:
                    libro.devolver()

            elif opcion == "7":
                biblioteca.guardar_libros()
                break

            else:
                print("Opción inválida.")
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()
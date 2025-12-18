# ejercicio4.
from __future__ import annotations

class Libro:
    def __init__(self, titulo: str, autor: str, anio: int):
        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.anio = int(anio)
        self.disponible = True

    def prestar(self) -> bool:
        if self.disponible:
            self.disponible = False
            return True
        return False

    def devolver(self) -> bool:
        if not self.disponible:
            self.disponible = True
            return True
        return False

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.titulo} - {self.autor} ({self.anio}) [{estado}]"


class LibroDigital(Libro):
    def __init__(self, titulo: str, autor: str, anio: int, formato: str, tamanoMB: float):
        super().__init__(titulo, autor, anio)
        self.formato = formato.strip().upper()
        self.tamanoMB = float(tamanoMB)

    def prestar(self) -> bool:
        # Siempre disponible
        return True

    def __str__(self) -> str:
        return f"{super().__str__()} (Digital {self.formato}, {self.tamanoMB:.1f}MB)"


class Biblioteca:
    def __init__(self, nombre: str):
        self.nombre = nombre.strip()
        self._libros: list[Libro] = []

    def agregar_libro(self, libro: Libro) -> None:
        self._libros.append(libro)

    def listar_libros(self) -> None:
        print(f"Biblioteca: {self.nombre}")
        for i, libro in enumerate(self._libros, start=1):
            print(f"{i}. {libro}")

    def buscar_por_autor(self, autor: str) -> list[Libro]:
        autor = autor.strip().lower()
        return [l for l in self._libros if l.autor.lower() == autor]

    def prestar_por_titulo(self, titulo: str) -> bool:
        titulo = titulo.strip().lower()
        for libro in self._libros:
            if libro.titulo.lower() == titulo:
                ok = libro.prestar()
                return ok
        return False


if __name__ == "__main__":
    biblio = Biblioteca("Biblioteca Central")

    # 3 libros físicos
    biblio.agregar_libro(Libro("Cien Años de Soledad", "Gabriel Garcia Marquez", 1967))
    biblio.agregar_libro(Libro("El Principito", "Antoine de Saint-Exupery", 1943))
    biblio.agregar_libro(Libro("1984", "George Orwell", 1949))

    # 2 libros digitales
    biblio.agregar_libro(LibroDigital("Clean Code", "Robert C. Martin", 2008, "PDF", 5.2))
    biblio.agregar_libro(LibroDigital("Python Crash Course", "Eric Matthes", 2019, "EPUB", 12.8))

    # Probar métodos
    print("\n• Listar todos los libros")
    biblio.listar_libros()

    print("\n• Prestar un libro físico (1984)")
    print("Prestado:", biblio.prestar_por_titulo("1984"))
    biblio.listar_libros()

    print("\n• Prestar un libro digital 5 veces (Clean Code)")
    for i in range(5):
        ok = biblio.prestar_por_titulo("Clean Code")
        print(f"Intento {i+1}: Prestado={ok}")

    print("\n• Intentar prestar un libro ya prestado (1984 de nuevo)")
    print("Prestado:", biblio.prestar_por_titulo("1984"))

    print("\n• Buscar libros por autor (George Orwell)")
    encontrados = biblio.buscar_por_autor("George Orwell")
    for l in encontrados:
        print("Encontrado:", l)

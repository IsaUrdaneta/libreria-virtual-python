from models.libro import Libro

class Tienda:
    def __init__(self):
        self.libros = [
            Libro("El señor de los anillos", "J. R. R. Tolkien", 10990, 389),
            Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 11990, 279),
            Libro("El Principito", "Antoine de Saint-Exupéry", 8990, 253),
            Libro("Lo que el viento se llevó", "Margaret Mitchell", 9990, 238),
            Libro("La Odisea", "Homero", 7990, 232),
        ]

        self.descuentos = {
            "Miguel de Cervantes": 0.10,
            "Margaret Mitchell": 0.10
        }

    def mostrar_libros(self):
        print("\n--- LIBROS DISPONIBLES ---")
        for libro in self.libros:
            if libro.stock > 0:
                print(libro)

    def filtrar_por_precio(self, minimo, maximo):
        print("\n--- RESULTADOS ---")
        encontrados = False

        for libro in self.libros:
            if minimo <= libro.precio <= maximo:
                print(f"{libro.titulo} - {libro.precio} CLP")
                encontrados = True

        if not encontrados:
            print("No hay libros en ese rango.")

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def obtener_descuento(self, autor):
        return self.descuentos.get(autor, 0)
class Libro:
    def __init__(self, titulo, autor, precio, stock):
        self.titulo = titulo
        self.autor = autor
        self.precio = precio
        self.stock = stock

    def hay_stock(self, cantidad):
        return self.stock >= cantidad

    def reducir_stock(self, cantidad):
        self.stock -= cantidad

    def __str__(self):
        return f"{self.titulo} - Stock: {self.stock} - Precio: {self.precio}"
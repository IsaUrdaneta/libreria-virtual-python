#Evaluacion final Modulo 2 - Isanevys Urdaneta
#LIBROS Y BYTES: Desarrollar un sistema que gestione su inventario y permita a los usuarios simular una compra en línea

from services.tienda import Tienda
from models.carrito import Carrito

def main():
    tienda = Tienda()
    carrito = Carrito()

    while True:
        print("\n--- LIBRERÍA VIRTUAL ---")
        print("1. Ver libros")
        print("2. Filtrar por precio")
        print("3. Comprar")
        print("4. Ver resumen y salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            tienda.mostrar_libros()

        elif opcion == "2":
            try:
                minimo = int(input("Precio mínimo: "))
                maximo = int(input("Precio máximo: "))
                tienda.filtrar_por_precio(minimo, maximo)
            except:
                print("Entrada inválida.")

        elif opcion == "3":
            titulo = input("Título: ")
            try:
                cantidad = int(input("Cantidad: "))
            except:
                print("Cantidad inválida.")
                continue

            libro = tienda.buscar_libro(titulo)

            if not libro:
                print("Libro no encontrado.")
                continue

            if not libro.hay_stock(cantidad):
                print("Stock insuficiente.")
                continue

            descuento = tienda.obtener_descuento(libro.autor)

            total, ahorro = carrito.agregar_compra(libro, cantidad, descuento)
            libro.reducir_stock(cantidad)

            print(f"Compra realizada. Total: {int(total)} CLP")

        elif opcion == "4":
            carrito.mostrar_resumen()
            print("Gracias por tu compra.")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
#Evaluacion final Modulo 2 - Isanevys Urdaneta
#LIBROS Y BYTES: Desarrollar un sistema que gestione su inventario y permita a los usuarios simular una compra en línea

#1. Crea una lista que contenga al menos cinco libros, 
#donde cada libro sea un diccionario con los atributos título (cadena de caracteres), 
#autor (cadena de caracteres), precio (decimal) y cantidad en stock (entero)

lista_libros = [{'Titulo':'El señor de los anillos', 'Autor': 'J. R. R. Tolkien', 'Precio': 10990, 'Stock': 389},
                {'Titulo':'Don Quijote de la Mancha', 'Autor': 'Miguel de Cervantes', 'Precio': 11990, 'Stock': 279},
                {'Titulo':'El Principito', 'Autor': 'Antoine de Saint-Exupéry', 'Precio': 8990, 'Stock': 253},
                {'Titulo':'Lo que el viento se llevó', 'Autor': 'Margaret Mitchell', 'Precio': 9990, 'Stock': 238},
                {'Titulo':'La Odisea', 'Autor': 'Homero', 'Precio': 7990, 'Stock': 232}]

#6. diccionario para almacenar descuentos especiales por autor. 
    #Por ejemplo, aplica un 10% de descuento en libro de un autor especifico

descuentos = {'Miguel de Cervantes':0.10, 'Margaret Mitchell':0.10}

#guardando lista de compras
compras = [] 

#2. Implementa una función llamada mostrar_libros_disponibles() que recorra la lista de libros 
#y muestre en pantalla los libros que tienen más de una unidad en stock usando una sentencia for y una condición if

def mostrar_libros_disponibles():
    print("\n--- LIBROS DISPONIBLES ---")
    for libro in lista_libros:
        if libro['Stock'] > 1:
            print(f"{libro['Titulo']} tiene {libro['Stock']} unidades en stock")


#3. Solicita al usuario que ingrese un rango de precios (mínimo y máximo) 
#y utiliza una sentencia if elif else para filtrar los libros 
#en el rango ingresado y mostrarlos en pantalla

def filtrar_por_precio():
#solicitando rango de precios al usuario
    print("\n--------------¿Cual libro quieres comprar?---------------")
    print("\n--------------Ingresa un rango de precios---------------")
    rango_inferior = int(input("Ingresa precio mínimo: "))
    rango_superior = int(input("Ingresa precio máximo: "))

    #recorriendo la lista de libros para verificar cual corresponde al precio indicado
    print("Libros que se ajustan a tu precio:")
    for libro in lista_libros:
        if libro['Precio'] > rango_inferior and libro['Precio'] < rango_superior:
            print(libro['Titulo'])

#4. Crea una función comprar_libros(título, cantidad) que reciba como 
#parámetros el título del libro y la cantidad a comprar

def comprar_libros(titulo, cantidad):
    titulo = titulo.lower() #convirtiendo la entrada del usuario a minúsculas
                  
    #Verificar si el libro está en el inventario y si la cantidad deseada está disponible    
    for libro in lista_libros:
        if  libro['Titulo'].lower() == titulo:
            
            #Si la compra es válida, restar la cantidad comprada al stock y mostrar el monto total de la compra
            if cantidad <= libro['Stock']:
                total = int(cantidad * libro['Precio'])
                libro['Stock'] = libro['Stock'] - cantidad #restando del stock

                #verificando el descuento
                autor = libro['Autor']
                descuento = descuentos.get(autor,0)
                monto_descuento = total * descuento
                total_con_descuento = int(total - monto_descuento)

                #guardar la compra
                compras.append({'Titulo': libro['Titulo'],
                    'Cantidad': cantidad,
                    'Subtotal': total,
                    'Descuento': monto_descuento,
                    'Total': total_con_descuento})

                if descuento == 0:
                    print(f"Has comprado {cantidad} ejemplares del libro {libro['Titulo'].title()}. Total pagado: {total} pesos.")

                else:
                    print(f"Se aplicó un descuento del 10%. Has comprado {cantidad} ejemplares "
                          f"del libro {libro['Titulo'].title()}. Total pagado: {total_con_descuento} pesos.")

            #Si la cantidad solicitada es mayor al stock disponible, mostrar un mensaje de error
            else:
                print(f"Solo hay disponible {libro['Stock']} ejemplares, no se puede procesar la compra.")
            return
    #si no se encuentra el libro    
    print("Libro no disponible en inventario.")

#7. Al finalizar la compra, muestra un resumen con el total de libros comprados, 
#el monto total pagado y el ahorro por descuentos

def mostrar_compras():
    print("\nResumen de compra:")
    if compras == []:
        print("No has comprado nada aún.")
        return
    
    total_gastado = 0
    total_descuento = 0

    for libro in compras:
        print(f"- {libro['Cantidad']} ejemplares de '{libro['Titulo'].title()}' - Total: {libro['Total']} pesos")
        total_gastado += libro['Total']
        total_descuento += libro['Descuento']
    
    print(f"\nTotal gastado: {int(total_gastado)} pesos")
    print(f"Total descuento acumulado: {int(total_descuento)} pesos")

#5. Uso de bucle while para iterar hasta que el usuario decida salir
#Implementa un bucle while que permita al usuario realizar múltiples compras hasta que ingrese una opción de salida

#Menú de interacción con usuario

while True:
    print("\n---Bienvenido a la librería virtual---")
    print("1. Mostrar libros disponibles")
    print("2. Filtrar por rango de precios")
    print("3. Comprar libro")
    print("4. Finalizar compra y mostrar factura")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        mostrar_libros_disponibles()
    
    elif opcion == "2":
        filtrar_por_precio()

    elif opcion == "3":
        titulo = str(input("Ingrese titulo del libro: "))
        cantidad = int(input("Ingrese cantidad requerida: "))
        
        if cantidad <= 0:
            print("Por favor ingrese una cantidad válida mayor que cero.")
        else:
            comprar_libros(titulo, cantidad)  # Solo se llama si la cantidad es válida
           
    elif opcion == "4":
        mostrar_compras()
        print("Gracias por su compra. ¡Hasta pronto!")
        break
    
    else:
        print("Opción no válida, intente nuevamente.")


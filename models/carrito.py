class Carrito:
    def __init__(self):
        self.compras = []

    def agregar_compra(self, libro, cantidad, descuento):
        subtotal = libro.precio * cantidad
        monto_descuento = subtotal * descuento
        total = subtotal - monto_descuento

        self.compras.append({
            "titulo": libro.titulo,
            "cantidad": cantidad,
            "subtotal": subtotal,
            "descuento": monto_descuento,
            "total": total
        })

        return total, monto_descuento

    def mostrar_resumen(self):
        if not self.compras:
            print("No has comprado nada.")
            return

        total_gastado = 0
        total_descuento = 0

        print("\n--- RESUMEN DE COMPRA ---")

        for compra in self.compras:
            print(f"{compra['cantidad']} x {compra['titulo']} → {compra['total']} CLP")
            total_gastado += compra['total']
            total_descuento += compra['descuento']

        print(f"\nTotal pagado: {int(total_gastado)} CLP")
        print(f"Ahorro total: {int(total_descuento)} CLP")
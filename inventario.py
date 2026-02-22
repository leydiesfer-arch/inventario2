class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.nombre}, Cantidad: {self.cantidad}, Precio: ${self.precio}"

class Inventario:
    def __init__(self):
        self.productos = self.cargar_inventario()

    def agregar_producto(self, producto):
        if producto.id_producto in self.productos:
            print("Error: Producto existente.")
        elif not producto.id_producto:
            print("Error: ID del producto no puede estar vacío.")
        else:
            self.productos[producto.id_producto] = producto
            if self.guardar_inventario():
                print("Producto agregado exitoso al inventario.")
            else:
                print("Error al agregar producto al inventario.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            if self.guardar_inventario():
                print("Producto eliminado exitoso del inventario.")
            else:
                print("Error al eliminar producto del inventario.")
        else:
            print("Error: Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].cantidad = cantidad
            if precio is not None:
                self.productos[id_producto].precio = precio
            if self.guardar_inventario():
                print("Producto actualizado exitoso en el inventario.")
            else:
                print("Error al actualizar producto en el inventario.")
        else:
            print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        for producto in self.productos.values():
            if nombre.lower() in producto.nombre.lower():
                print(producto)

    def mostrar_inventario(self):
        for producto in self.productos.values():
            print(producto)

    def calcular_valor_total(self):
        total = sum(producto.precio * producto.cantidad for producto in self.productos.values())
        print(f"Valor total del inventario: ${total}")

    def guardar_inventario(self):
        try:
            with open('inventario.txt', 'w') as f:
                for producto in self.productos.values():
                    f.write(f"{producto.id_producto},{producto.nombre},{producto.cantidad},{producto.precio}\n")
            return True
        except PermissionError:
            print("Error: No tienes permiso para escribir en el archivo de inventario.")
            return False
        except Exception as e:
            print(f"Error al guardar el inventario: {e}")
            return False

    def cargar_inventario(self):
        try:
            productos = {}
            with open('inventario.txt', 'r') as f:
                for linea in f:
                    id_producto, nombre, cantidad, precio = linea.strip().split(',')
                    productos[id_producto] = Producto(id_producto, nombre, int(cantidad), float(precio))
            print("Inventario cargado exitosamente.")
            return productos
        except FileNotFoundError:
            print("No se encontró el archivo de inventario. Se creará un nuevo inventario.")
            return {}
        except PermissionError:
            print("Error: No tienes permiso para leer el archivo de inventario.")
            return {}
        except Exception as e:
            print(f"Error al leer el archivo de inventario: {e}")
            return {}

def menu():
    inventario = Inventario()
    while True:
        print("\n1. Agregar Producto\n2. Eliminar Producto\n3. Actualizar Producto\n4. Buscar Producto\n5. Mostrar Inventario\n6. Calcular Valor Total\n7. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == '7':
            break
        elif opcion == '1':
            id_producto = input("Ingrese el ID del producto: ")
            nombre = input("Ingrese el nombre del producto: ")
            try:
                cantidad = int(input("Ingrese la cantidad del producto: "))
                precio = float(input("Ingrese el precio del producto: "))
                id_producto = id_producto
                nombre = nombre
                cantidad = cantidad
                precio = precio
                producto = Producto(id_producto, nombre, cantidad, precio)
                inventario.agregar_producto(producto)
            except ValueError:
                print("Error: Cantidad y precio deben ser números válidos.")
        elif opcion == '2':
            id_producto = input("Ingrese el ID del producto a eliminar: ")
            inventario.eliminar_producto(id_producto)
        elif opcion == '3':
            id_producto = input("Ingrese el ID del producto a actualizar: ")
            try:
                cantidad = input("Ingrese la nueva cantidad (dejar en blanco si no desea cambiar): ")
                precio = input("Ingrese el nuevo precio (dejar en blanco si no desea cambiar): ")
                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None
                inventario.actualizar_producto(id_producto, cantidad, precio)
            except ValueError:
                print("Error: Cantidad y precio deben ser números válidos.")
        elif opcion == '4':
            nombre = input("Ingrese el nombre del producto a buscar: ")
            inventario.buscar_producto(nombre)
        elif opcion == '5':
            inventario.mostrar_inventario()
        elif opcion == '6':
            inventario.calcular_valor_total()

if __name__ == "__main__":
    menu()
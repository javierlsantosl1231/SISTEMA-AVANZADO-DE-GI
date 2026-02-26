"""
=========================================================
SISTEMA AVANZADO DE GESTIÓN DE INVENTARIO
Autor: Javier Santos
Descripción: Sistema basado en Programación Orientada a Objetos que utiliza colecciones (diccionarios, listas)
y almacenamiento persistente en archivos JSON.
=========================================================
"""

import json
import os


# =========================================================
# CLASE PRODUCTO
# =========================================================

class Producto:
    """
    Representa un producto dentro del inventario.

    Atributos:
        __id (str): Identificador único del producto.
        __nombre (str): Nombre del producto.
        __cantidad (int): Cantidad disponible.
        __precio (float): Precio unitario.
    """

    def __init__(self, id_producto: str, nombre: str, cantidad: int, precio: float):
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # -------------------------
    # MÉTODOS GETTERS
    # -------------------------

    def get_id(self) -> str:
        return self.__id

    def get_nombre(self) -> str:
        return self.__nombre

    def get_cantidad(self) -> int:
        return self.__cantidad

    def get_precio(self) -> float:
        return self.__precio

    # -------------------------
    # MÉTODOS SETTERS
    # -------------------------

    def set_cantidad(self, nueva_cantidad: int):
        if nueva_cantidad >= 0:
            self.__cantidad = nueva_cantidad
        else:
            raise ValueError("La cantidad no puede ser negativa.")

    def set_precio(self, nuevo_precio: float):
        if nuevo_precio >= 0:
            self.__precio = nuevo_precio
        else:
            raise ValueError("El precio no puede ser negativo.")

    # -------------------------
    # SERIALIZACIÓN
    # -------------------------

    def to_dict(self) -> dict:
        """
        Convierte el objeto Producto en un diccionario
        para poder guardarlo en un archivo JSON.
        """
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }

    @staticmethod
    def from_dict(data: dict):
        """
        Reconstruye un objeto Producto a partir
        de un diccionario (deserialización).
        """
        return Producto(
            data["id"],
            data["nombre"],
            data["cantidad"],
            data["precio"]
        )


# =========================================================
# CLASE INVENTARIO
# =========================================================

class Inventario:
    """
    Gestiona una colección de productos utilizando
    un diccionario para optimizar búsquedas por ID.
    """

    def __init__(self):
        # Diccionario principal:
        # clave -> ID del producto
        # valor -> Objeto Producto
        self.productos: dict[str, Producto] = {}

    # -----------------------------------------------------
    # OPERACIONES CRUD
    # -----------------------------------------------------

    def añadir_producto(self, producto: Producto):
        if producto.get_id() in self.productos:
            raise KeyError("El ID ya existe en el inventario.")
        self.productos[producto.get_id()] = producto

    def eliminar_producto(self, id_producto: str):
        if id_producto not in self.productos:
            raise KeyError("Producto no encontrado.")
        del self.productos[id_producto]

    def actualizar_producto(self, id_producto: str, cantidad=None, precio=None):
        if id_producto not in self.productos:
            raise KeyError("Producto no encontrado.")

        producto = self.productos[id_producto]

        if cantidad is not None:
            producto.set_cantidad(cantidad)

        if precio is not None:
            producto.set_precio(precio)

    def buscar_por_nombre(self, nombre: str) -> list:
        """
        Retorna una lista de productos cuyo nombre
        contiene el texto indicado.
        """
        return [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]

    def obtener_todos(self) -> list:
        """
        Devuelve todos los productos como lista.
        """
        return list(self.productos.values())

    # -----------------------------------------------------
    # PERSISTENCIA EN ARCHIVOS
    # -----------------------------------------------------

    def guardar_archivo(self, archivo="inventario.json"):
        """
        Serializa el diccionario de productos
        y lo guarda en formato JSON.
        """
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(
                {id: prod.to_dict() for id, prod in self.productos.items()},
                f,
                indent=4
            )

    def cargar_archivo(self, archivo="inventario.json"):
        """
        Carga los datos desde el archivo JSON
        y reconstruye los objetos Producto.
        """
        if not os.path.exists(archivo):
            return

        with open(archivo, "r", encoding="utf-8") as f:
            data = json.load(f)

            for id, prod_data in data.items():
                self.productos[id] = Producto.from_dict(prod_data)


# =========================================================
# INTERFAZ DE USUARIO
# =========================================================

def mostrar_producto(p: Producto):
    print(f"ID: {p.get_id()} | "
          f"Nombre: {p.get_nombre()} | "
          f"Cantidad: {p.get_cantidad()} | "
          f"Precio: ${p.get_precio():.2f}")


def menu():
    inventario = Inventario()
    inventario.cargar_archivo()

    while True:
        print("\n===== SISTEMA AVANZADO DE INVENTARIO =====")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto")
        print("5. Mostrar todos")
        print("6. Guardar y salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                id_p = input("ID: ")
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                inventario.añadir_producto(
                    Producto(id_p, nombre, cantidad, precio)
                )
                print("Producto añadido correctamente.")

            elif opcion == "2":
                inventario.eliminar_producto(input("ID: "))
                print("Producto eliminado.")

            elif opcion == "3":
                id_p = input("ID: ")
                cantidad = input("Nueva cantidad (Enter para omitir): ")
                precio = input("Nuevo precio (Enter para omitir): ")

                inventario.actualizar_producto(
                    id_p,
                    int(cantidad) if cantidad else None,
                    float(precio) if precio else None
                )
                print("Producto actualizado.")

            elif opcion == "4":
                resultados = inventario.buscar_por_nombre(input("Nombre: "))
                for p in resultados:
                    mostrar_producto(p)

            elif opcion == "5":
                for p in inventario.obtener_todos():
                    mostrar_producto(p)

            elif opcion == "6":
                inventario.guardar_archivo()
                print("Inventario guardado. Saliendo...")
                break

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()
    
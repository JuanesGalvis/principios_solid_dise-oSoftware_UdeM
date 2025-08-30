from typing import List
from .modelos import Product
from .reglas import ManejadorReglas

class Item:
    def __init__(self, producto: Product, cantidad_usuario: float):
        self.producto = producto
        self.cantidad_usuario = cantidad_usuario

    def calcular_total(self, manejador_reglas: ManejadorReglas) -> float:
        regla = manejador_reglas.obtener_regla(self.producto)
        return regla.calcular_total(self.cantidad_usuario, self.producto)

class Carrito:
    def __init__(self, manejador_reglas: ManejadorReglas):
        self.items: List[Item] = []
        self.manejador_reglas = manejador_reglas

    def agregar_item(self, producto: Product, cantidad_usuario: float) -> None:
        if cantidad_usuario <= 0:
            raise ValueError('La cantidad debe ser mayor que 0')

        # Convertir cantidad a la unidad de stock para ver y descontar
        if producto.unidad_stock == 'gramos':
            cantidad_en_stock = cantidad_usuario * 1000.0
        else:
            cantidad_en_stock = cantidad_usuario

        if not producto.unidades_disponibles >= cantidad_en_stock:
            raise ValueError(f'No hay suficiente stock para {producto.sku}')

        for it in self.items:
            if it.producto.sku == producto.sku:
                it.cantidad_usuario += cantidad_usuario
                producto.unidades_disponibles -= cantidad_en_stock
                return

        producto.unidades_disponibles -= cantidad_en_stock
        self.items.append(Item(producto, cantidad_usuario))

    def borrar_item(self, sku: str) -> bool:
        for i, it in enumerate(self.items):
            if it.producto.sku == sku:
                if it.producto.unidad_stock == 'gramos':
                    cantidad_en_stock = it.cantidad_usuario * 1000.0
                else:
                    cantidad_en_stock = it.cantidad_usuario
                it.producto.unidades_disponibles += cantidad_en_stock
                del self.items[i]
                return True
        return False

    def calcular_total(self) -> float:
        total = 0.0
        for it in self.items:
            total += it.calcular_total(self.manejador_reglas)
        return total

    def vaciar(self) -> None:
        self.items = []

    def mostrar(self) -> None:
        if not self.items:
            print('Carrito vacío.')
            return
        print('Contenido del carrito:')
        for it in self.items:
            unidad = 'kg' if it.producto.unidad_stock == 'gramos' else 'u'
            total_linea = it.calcular_total(self.manejador_reglas)
            print(f' - {it.producto.sku} | {it.producto.nombre} | {it.cantidad_usuario} {unidad} -> {total_linea:.2f}')
        print(f'Total compra: {self.calcular_total():.2f}')

from abc import ABC, abstractmethod
from .modelos import Product

class ReglaPrecio(ABC):
    @abstractmethod
    def es_aplicable(self, producto: Product) -> bool:
        pass

    @abstractmethod
    def calcular_total(self, cantidad_usuario: float, producto: Product) -> float:
        pass

class ReglaPrecioNormal(ReglaPrecio):
    def es_aplicable(self, producto: Product) -> bool:
        return producto.sku.upper().startswith('EA')

    def calcular_total(self, cantidad_usuario: float, producto: Product) -> float:
        return cantidad_usuario * producto.precio_unitario

class ReglaPrecioPorPeso(ReglaPrecio):
    # Producto WE: precio_unitario is per GRAM; user provides KG.
    def es_aplicable(self, producto: Product) -> bool:
        return producto.sku.upper().startswith('WE')

    def calcular_total(self, cantidad_usuario: float, producto: Product) -> float:
        gramos = cantidad_usuario * 1000.0
        return gramos * producto.precio_unitario

class ReglaPrecioEspecial(ReglaPrecio):
    # SP products: 20% per each 3 units up to 50%
    def es_aplicable(self, producto: Product) -> bool:
        return producto.sku.upper().startswith('SP')

    def calcular_total(self, cantidad_usuario: float, producto: Product) -> float:
        unidades = int(cantidad_usuario)
        fraccion = cantidad_usuario - unidades
        grupos = unidades // 3
        descuento = min(0.20 * grupos, 0.50)
        subtotal_enteras = unidades * producto.precio_unitario
        subtotal_fraccion = fraccion * producto.precio_unitario
        return subtotal_enteras * (1 - descuento) + subtotal_fraccion

class ManejadorReglas:
    def __init__(self, reglas=None):
        self.reglas = reglas or []

    def obtener_regla(self, producto: Product) -> ReglaPrecio:
        for regla in self.reglas:
            if regla.es_aplicable(producto):
                return regla
        raise RuntimeError(f'No existe regla definida para el producto {producto.sku}')

from typing import List, Optional
from .modelos import Product, Sale
from .persistencia import load_products, save_products, load_sales
from .reglas import ReglaPrecioNormal, ReglaPrecioPorPeso, ReglaPrecioEspecial, ManejadorReglas

class Tienda:
    def __init__(self):
        # cargar productos y reglas
        self.productos: List[Product] = load_products()
        reglas = [ReglaPrecioNormal(), ReglaPrecioPorPeso(), ReglaPrecioEspecial()]
        self.manejador_reglas = ManejadorReglas(reglas)

    def listar_productos(self) -> None:
        print('Productos disponibles:')
        for p in self.productos:
            if p.unidad_stock == 'gramos':
                print(f' SKU: {p.sku} | {p.nombre} | stock: {p.unidades_disponibles/1000:.3f} kg | precio: {p.precio_unitario:.6f} (por gramo)')
            else:
                print(f' SKU: {p.sku} | {p.nombre} | stock: {p.unidades_disponibles} unidades | precio: {p.precio_unitario:.2f}')

    def obtener_producto(self, sku: str) -> Optional[Product]:
        for p in self.productos:
            if p.sku == sku:
                return p
        return None

    def crear_producto(self, product: Product) -> None:
        if self.obtener_producto(product.sku) is not None:
            raise ValueError('SKU ya existe')
        self.productos.append(product)
        save_products(self.productos)

    def eliminar_producto(self, sku: str) -> bool:
        for i, p in enumerate(self.productos):
            if p.sku == sku:
                del self.productos[i]
                save_products(self.productos)
                return True
        return False

    def cambiar_precio(self, sku: str, nuevo_precio: float) -> bool:
        p = self.obtener_producto(sku)
        if p is None:
            return False
        p.precio_unitario = nuevo_precio
        save_products(self.productos)
        return True

    def total_ventas_acumuladas(self) -> float:
        ventas = load_sales()
        return sum(v.total for v in ventas)

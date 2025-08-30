from .tienda import Tienda
from .carrito import Carrito
from .ventas import registrar_venta
from .persistencia import load_products, load_sales
from .modelos import Product, SaleItem
from .reportes import top_productos_vendidos, plot_ventas_por_fecha
from datetime import datetime

def input_fecha(prompt='Fecha (DD/MM/YYYY): '):
    s = input(prompt).strip()
    try:
        datetime.strptime(s, '%d/%m/%Y')
        return s
    except Exception:
        raise ValueError('Formato de fecha inválido. Use DD/MM/YYYY.')

def main():
    tienda = Tienda()
    carrito = Carrito(tienda.manejador_reglas)
    usuario_nombre = input('Nombre de usuario: ').strip() or 'cliente'

    while True:
        print('\n--- MENU PRINCIPAL ---')
        print('1) Usuario')
        print('2) Negocio')
        print('3) Reportes')
        print('0) Salir')
        opt = input('Elige opción: ').strip()
        try:
            if opt == '1':
                menu_usuario(tienda, carrito, usuario_nombre)
            elif opt == '2':
                menu_negocio(tienda)
            elif opt == '3':
                menu_reportes(tienda)
            elif opt == '0':
                print('Saliendo...')
                break
            else:
                print('Opción inválida')
        except Exception as e:
            print('Error:', e)

def menu_usuario(tienda: Tienda, carrito: Carrito, usuario_nombre: str):
    while True:
        print('\n--- USUARIO ---')
        print('1) Listar productos')
        print('2) Agregar producto al carrito')
        print('3) Eliminar item del carrito')
        print('4) Mostrar carrito')
        print('5) Finalizar compra')
        print('0) Volver')
        opt = input('Opción: ').strip()
        try:
            if opt == '1':
                tienda.listar_productos()
            elif opt == '2':
                sku = input('SKU: ').strip()
                p = tienda.obtener_producto(sku)
                if p is None:
                    print('SKU no encontrado')
                    continue
                if p.unidad_stock == 'gramos':
                    cantidad = float(input('Cantidad en KG (ej: 0.5): ').strip())
                else:
                    cantidad = float(input('Cantidad en unidades: ').strip())
                carrito.agregar_item(p, cantidad)
                for it in carrito.items:
                    if it.producto.sku == sku:
                        total_linea = it.calcular_total(tienda.manejador_reglas)
                        break
                else:
                    total_linea = 0.0
                print(f'Agregado. Total línea: {total_linea:.2f}. Total carrito: {carrito.calcular_total():.2f}')
            elif opt == '3':
                sku = input('SKU a eliminar del carrito: ').strip()
                ok = carrito.borrar_item(sku)
                print('Eliminado' if ok else 'No encontrado')
            elif opt == '4':
                carrito.mostrar()
            elif opt == '5':
                if not carrito.items:
                    print('Carrito vacío. No se puede finalizar.')
                    continue
                fecha = input_fecha()
                items = [SaleItem(sku=it.producto.sku, cantidad=it.cantidad_usuario, subtotal=it.calcular_total(tienda.manejador_reglas)) for it in carrito.items]
                total = carrito.calcular_total()
                registrar_venta(fecha, items, total)
                carrito.vaciar()
                print(f'Compra concretada por {total:.2f} en fecha {fecha}')
            elif opt == '0':
                break
            else:
                print('Opción inválida')
        except Exception as e:
            print('Error:', e)

def menu_negocio(tienda: Tienda):
    while True:
        print('\n--- NEGOCIO ---')
        print('1) Crear nuevo producto')
        print('2) Eliminar producto')
        print('3) Cambiar precio a producto')
        print('4) Mostrar total ventas tienda')
        print('0) Volver')
        opt = input('Opción: ').strip()
        try:
            if opt == '1':
                sku = input('SKU (EA.. / WE.. / SP..): ').strip()
                nombre = input('Nombre: ').strip()
                descripcion = input('Descripcion: ').strip()
                if sku.upper().startswith('WE'):
                    unidad_stock = 'gramos'
                    stock_kg = float(input('Stock inicial en KG (ej: 10): ').strip())
                    unidades_disponibles = stock_kg * 1000.0
                    precio_por_kg = float(input('Precio por KG (ej: 2000): ').strip())
                    precio_unitario = precio_por_kg / 1000.0  # por GRAMO
                else:
                    unidad_stock = 'unidades'
                    unidades_disponibles = float(input('Stock inicial en unidades: ').strip())
                    precio_unitario = float(input('Precio por unidad: ').strip())
                p = Product(sku=sku, nombre=nombre, descripcion=descripcion, unidades_disponibles=unidades_disponibles, precio_unitario=precio_unitario, unidad_stock=unidad_stock)
                tienda.crear_producto(p)
                print('Producto creado y guardado.')
            elif opt == '2':
                sku = input('SKU a eliminar: ').strip()
                ok = tienda.eliminar_producto(sku)
                print('Eliminado' if ok else 'No encontrado')
            elif opt == '3':
                sku = input('SKU: ').strip()
                p = tienda.obtener_producto(sku)
                if p is None:
                    print('SKU no encontrado')
                    continue
                if p.unidad_stock == 'gramos':
                    precio_kg = float(input('Nuevo precio por KG: ').strip())
                    nuevo_precio = precio_kg / 1000.0
                else:
                    nuevo_precio = float(input('Nuevo precio por unidad: ').strip())
                tienda.cambiar_precio(sku, nuevo_precio)
                print('Precio actualizado.')
            elif opt == '4':
                total = tienda.total_ventas_acumuladas()
                print(f'Total ventas acumuladas: {total:.2f}')
            elif opt == '0':
                break
            else:
                print('Opción inválida')
        except Exception as e:
            print('Error:', e)

def menu_reportes(tienda: Tienda):
    from .persistencia import load_sales, load_products
    ventas = load_sales()
    productos = load_products()
    while True:
        print('\n--- REPORTES ---')
        print('1) Top productos más vendidos')
        print('2) Gráfica ventas por fecha (se guarda en data/)')
        print('0) Volver')
        opt = input('Opción: ').strip()
        if opt == '1':
            top = top_productos_vendidos(ventas, productos, top_n=10)
            if not top:
                print('No hay ventas registradas.')
            else:
                print('Top vendidos (SKU, cantidad):')
                for sku, cant in top:
                    print(f' - {sku}: {cant}')
        elif opt == '2':
            out = 'data/ventas_por_fecha.png'
            plot_ventas_por_fecha(ventas, out)
            print(f'Gráfica guardada en {out}')
        elif opt == '0':
            break
        else:
            print('Opción inválida')

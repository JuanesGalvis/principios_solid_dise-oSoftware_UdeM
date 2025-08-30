from typing import List
from .modelos import Sale, SaleItem
from .persistencia import load_sales, save_sales

def registrar_venta(fecha: str, items: List[SaleItem], total: float) -> None:
    sales = load_sales()
    sale = Sale(fecha=fecha, items=items, total=total)
    sales.append(sale)
    save_sales(sales)

from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class Product:
    sku: str
    nombre: str
    descripcion: str
    unidades_disponibles: float  # stored in same unit as unidad_stock
    precio_unitario: float      # for WE -> price per GRAM; for EA/SP -> price per unit
    unidad_stock: str           # 'gramos' or 'unidades'

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> 'Product':
        return Product(
            sku=d['sku'],
            nombre=d.get('nombre',''),
            descripcion=d.get('descripcion',''),
            unidades_disponibles=float(d.get('unidades_disponibles',0)),
            precio_unitario=float(d.get('precio_unitario',0)),
            unidad_stock=d.get('unidad_stock','unidades')
        )

@dataclass
class SaleItem:
    sku: str
    cantidad: float  # cantidad as entered by user (kg for gramos products; units otherwise)
    subtotal: float

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(d):
        return SaleItem(sku=d['sku'], cantidad=float(d['cantidad']), subtotal=float(d['subtotal']))

@dataclass
class Sale:
    fecha: str  # 'DD/MM/YYYY'
    items: List[SaleItem]
    total: float

    def to_dict(self):
        return {
            'fecha': self.fecha,
            'items': [i.to_dict() for i in self.items],
            'total': self.total
        }

    @staticmethod
    def from_dict(d):
        items = [SaleItem.from_dict(i) for i in d.get('items',[])]
        return Sale(fecha=d['fecha'], items=items, total=float(d['total']))

from typing import List, Dict, Tuple
from .modelos import Sale, Product
from collections import defaultdict
import matplotlib.pyplot as plt
import os

def top_productos_vendidos(ventas: List[Sale], productos: List[Product], top_n: int = 10) -> List[Tuple[str, float]]:
    acumulado = defaultdict(float)
    for v in ventas:
        for it in v.items:
            acumulado[it.sku] += float(it.cantidad)
    sorted_items = sorted(acumulado.items(), key=lambda x: x[1], reverse=True)
    return sorted_items[:top_n]

def ventas_por_fecha(ventas: List[Sale]) -> Dict[str, float]:
    suma = defaultdict(float)
    for v in ventas:
        suma[v.fecha] += float(v.total)
    return dict(suma)

def plot_ventas_por_fecha(ventas: List[Sale], output_path: str):
    suma = ventas_por_fecha(ventas)
    from datetime import datetime
    fechas_ordenadas = sorted(suma.keys(), key=lambda d: datetime.strptime(d, '%d/%m/%Y'))
    valores = [suma[f] for f in fechas_ordenadas]

    plt.figure(figsize=(8,4))
    plt.plot(fechas_ordenadas, valores, marker='o')
    plt.xlabel('Fecha')
    plt.ylabel('Total ventas')
    plt.title('Ventas por fecha')
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

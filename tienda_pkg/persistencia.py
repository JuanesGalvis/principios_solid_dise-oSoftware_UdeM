\
import json, os, pathlib
from typing import List
from .modelos import Product, Sale

BASE = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = BASE / 'data'
PRODUCTS_FILE = DATA_DIR / 'productos.json'
SALES_FILE = DATA_DIR / 'ventas.json'

def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)
    # Initialize files if not present
    if not PRODUCTS_FILE.exists():
        PRODUCTS_FILE.write_text('[]', encoding='utf8')
    if not SALES_FILE.exists():
        SALES_FILE.write_text('[]', encoding='utf8')

def load_products() -> List[Product]:
    ensure_data_dir()
    with open(PRODUCTS_FILE, 'r', encoding='utf8') as f:
        data = json.load(f)
    return [Product.from_dict(d) for d in data]

def save_products(products: List[Product]):
    ensure_data_dir()
    with open(PRODUCTS_FILE, 'w', encoding='utf8') as f:
        json.dump([p.to_dict() for p in products], f, ensure_ascii=False, indent=2)

def load_sales() -> List[Sale]:
    ensure_data_dir()
    with open(SALES_FILE, 'r', encoding='utf8') as f:
        data = json.load(f)
    return [Sale.from_dict(d) for d in data]

def save_sales(sales: List[Sale]):
    ensure_data_dir()
    with open(SALES_FILE, 'w', encoding='utf8') as f:
        json.dump([s.to_dict() for s in sales], f, ensure_ascii=False, indent=2)

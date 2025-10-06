from functools import lru_cache
import time
from copy import deepcopy
from core.domain import Product, Category, Cart, CartItem, Order

# -------------------- Lab 1 --------------------

def add_to_cart(cart: Cart, product_id: str, quantity: int):
    new_cart = deepcopy(cart)
    existing = next((i for i in new_cart.items if i.product_id == product_id), None)
    if existing:
        existing.quantity += quantity
    else:
        new_cart.items.append(CartItem(product_id=product_id, quantity=quantity))
    return new_cart

def remove_from_cart(cart: Cart, product_id: str):
    new_cart = deepcopy(cart)
    new_cart.items = [i for i in new_cart.items if i.product_id != product_id]
    return new_cart

def checkout(cart: Cart, products: list[Product] = None, timestamp: str = "2025-10-06T00:00:00"):
    if not products:
        return Order(id="o1", user_id=cart.user_id, items=cart.items, total_price=0, timestamp=timestamp)
    id_to_product = {p.id: p for p in products}
    total = sum(id_to_product[i.product_id].price * i.quantity for i in cart.items if i.product_id in id_to_product)
    return Order(id="o1", user_id=cart.user_id, items=deepcopy(cart.items), total_price=total, timestamp=timestamp)

def total_sales(orders: list[Order]):
    return sum(order.total_price for order in orders)

# -------------------- Lab 2 --------------------

def by_category(category_id: str):
    return lambda p: p.category_id == category_id

def by_price_range(min_price: float, max_price: float):
    return lambda p: min_price <= p.price <= max_price

def by_tag(tag: str):
    return lambda p: tag in p.tags

def flatten_categories(categories: list[Category], parent_id: str = None):
    flat = []
    for c in categories:
        if getattr(c, 'parent', None) == parent_id:
            flat.append(c)
            flat.extend(flatten_categories(categories, c.id))
    return tuple(flat)

def collect_products_recursive(categories: list[Category], products: list[Product], parent_id: str):
    flat_categories = flatten_categories(categories, parent_id)
    ids = [c.id for c in flat_categories] + [parent_id]
    return tuple(p for p in products if p.category_id in ids)

# -------------------- Lab 3 --------------------

def top_products_logic(orders: list[Order], products: list[Product], k=3):
    sales = {}
    for order in orders:
        for item in order.items:
            sales[item.product_id] = sales.get(item.product_id, 0) + item.quantity
    sorted_ids = sorted(sales, key=sales.get, reverse=True)
    id_to_product = {p.id: p for p in products}
    return tuple(id_to_product[i] for i in sorted_ids[:k] if i in id_to_product)

@lru_cache(maxsize=None)
def top_products_memoized(orders: tuple, products: tuple, k=3):
    time.sleep(2.5)
    sales = {}
    for order in orders:
        for item in order.items:
            sales[item.product_id] = sales.get(item.product_id, 0) + item.quantity
    sorted_ids = sorted(sales, key=sales.get, reverse=True)
    id_to_product = {p.id: p for p in products}
    return tuple(id_to_product[i] for i in sorted_ids[:k] if i in id_to_product)

@lru_cache(maxsize=None)
def top_products_memoization_speed(orders: tuple, products: tuple, k=3):
    time.sleep(2.5)
    sales = {}
    for order in orders:
        for item in order.items:
            sales[item.product_id] = sales.get(item.product_id, 0) + item.quantity
    sorted_ids = sorted(sales, key=sales.get, reverse=True)
    id_to_product = {p.id: p for p in products}
    return tuple(id_to_product[i] for i in sorted_ids[:k] if i in id_to_product)

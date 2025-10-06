class Product:
    def __init__(self, id: str, name: str, price: float, category_id: str, tags: list, stock: int):
        self.id = id
        self.name = name
        self.price = price
        self.category_id = category_id
        self.tags = tags
        self.stock = stock


class CartItem:
    def __init__(self, product_id: str, quantity: int):
        self.product_id = product_id
        self.quantity = quantity


class Cart:
    def __init__(self, user_id: str, items: list):
        self.user_id = user_id
        self.items = items


class Order:
    def __init__(self, id: str, user_id: str, items: list, total_price: float, timestamp: str):
        self.id = id
        self.user_id = user_id
        self.items = items
        self.total_price = total_price
        self.timestamp = timestamp


class Category:
    def __init__(self, id: str, name: str, parent: str | None = None):
        self.id = id
        self.name = name
        self.parent = parent


class Discount:
    def __init__(self, percent: float):
        self.percent = percent

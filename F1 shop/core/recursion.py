from typing import List, Dict, Any
from core.domain import Category, Product


def flatten_categories(categories: List[Category], target_category_id: str) -> List[Category]:
    """Белгілі бір категория және оның барлық ішкі категорияларын тізім түрінде қайтарады."""
    result = []
    
    # Басты категорияны табу
    target_category = next((c for c in categories if c.id == target_category_id), None)
    if target_category is None:
        return result
    
    # Басты категорияны қосу
    result.append(target_category)
    
    # Басты категорияның тікелей ішкі категорияларын табу
    direct_children = [c for c in categories if c.parent == target_category_id]
    
    # Әрбір ішкі категория үшін рекурсивті түрде ішкі категорияларды жинау
    for child in direct_children:
        result.extend(flatten_categories(categories, child.id))
    
    return result


def collect_products_recursive(categories: List[Category], products: List[Product], target_category_id: str) -> List[Product]:
    """Белгілі бір категория және оның барлық ішкі категорияларындағы өнімдерді рекурсивті түрде жинайды."""
    result = []
    
    # Берілген категориядағы өнімдерді іздеу
    result.extend([p for p in products if p.category_id == target_category_id])
    
    # Берілген категорияның тікелей ішкі категорияларын табу
    subcategories = [c for c in categories if c.parent == target_category_id]
    
    # Әрбір ішкі категория үшін рекурсивті түрде өнімдерді жинау
    for subcategory in subcategories:
        result.extend(collect_products_recursive(categories, products, subcategory.id))
    
    return result
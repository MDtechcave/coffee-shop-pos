
from sqlalchemy.orm import Session

from app.repositories.product_repository import (
    create_product,
    get_product_by_id,
    get_product_by_category,
    get_all_products
)

from app.repositories.category_repository import get_category_by_id


def create_product_service(db: Session, product_data: dict):
    # Check whether the category exists
    category = get_category_by_id(db, product_data["category_id"])

    if not category:
        raise ValueError("Category does not exist")

    # Create the product if the category exists
    return create_product(db, product_data)


def get_product_service(db: Session, product_id: int):
    product = get_product_by_id(db, product_id)

    if not product:
        raise ValueError("Product not found")

    return product


def get_products_by_category_service(db: Session, category_id: int):
    category = get_category_by_id(db, category_id)

    if not category:
        raise ValueError("Category does not exist")

    return get_product_by_category(db, category_id)


def get_all_products_service(db: Session):
    return get_all_products(db)

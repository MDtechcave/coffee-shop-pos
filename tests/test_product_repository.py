
from decimal import Decimal

from app.repositories.product_repository import create_product, get_product_by_id, get_product_by_category, get_all_products
from app.repositories.category_repository import create_category


def test_create_product(db_session):
    category = create_category(db_session, {
        "name": "Hot Drinks",
        "description": "Coffee and tea"
    })

    product_data = {
        "name": "Cappuccino",
        "description": "Hot Beverage",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": category.id
    }

    product = create_product(db_session, product_data)

    assert product.id is not None
    assert product.name == "Cappuccino"
    assert product.description == "Hot Beverage"
    assert product.price == Decimal("35.00")
    assert product.is_available is True
    assert product.category_id == category.id

def test_get_product_by_id(db_session):
    category = create_category(db_session, {
        "name": "Hot Drinks",
        "description": "Coffee and tea"
    }) 

    product_data = {
        "name": "Cappuccino",
        "description": "Hot Beverage",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": category.id
    }

    created_product = create_product(db_session, product_data)

    found_product = get_product_by_id(db_session, created_product.id)

    assert found_product is not None
    assert found_product.id == created_product.id
    assert found_product.name == created_product.name


def test_get_product_by_category(db_session):
    category = create_category(db_session, {
        "name": "Hot Drinks",
        "description": "Coffee and tea"
    })

    cappuccino_data = {
        "name": "Cappuccino",
        "description": "Hot Beverage",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": category.id
    }

    latte_data = {
        "name": "Latte",
        "description": "Milk coffee",
        "price": Decimal("40.00"),
        "is_available": True,
        "category_id": category.id
    }

    cappuccino = create_product(db_session, cappuccino_data)
    latte = create_product(db_session, latte_data)

    products = get_product_by_category(db_session, category.id)

    assert isinstance(products, list)
    assert cappuccino.id in [product.id for product in products]
    assert latte.id in [product.id for product in products]

def test_get_all_products(db_session):
    category = create_category(db_session, {
        "name": "Hot Drinks",
        "description": "Coffee and tea"
    })

    product_data = {
        "name": "Cappuccino",
        "description": "Hot Beverage",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": category.id
    }

    created_product = create_product(db_session, product_data)

    products = get_all_products(db_session)

    assert isinstance(products, list)
    assert created_product.id in [product.id for product in products]

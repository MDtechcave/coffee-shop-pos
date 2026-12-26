
from decimal import Decimal

import pytest

from app.services.product_service import (
    create_product_service,
    get_product_service,
    get_products_by_category_service,
    get_all_products_service
)

from app.repositories.category_repository import create_category


def test_create_product_service(db_session):
    category = create_category(db_session, {
        "name": "Hot Drinks",
        "description": "Coffee and tea"
    })

    product_data = {
        "name": "Cappuccino",
        "description": "Hot coffee",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": category.id
    }

    product = create_product_service(db_session, product_data)

    assert product.id is not None
    assert product.name == "Cappuccino"
    assert product.category_id == category.id


def test_create_product_with_invalid_category(db_session):
    product_data = {
        "name": "Cappuccino",
        "description": "Hot coffee",
        "price": Decimal("35.00"),
        "is_available": True,
        "category_id": 9999
    }

    with pytest.raises(ValueError, match="Category does not exist"):
        create_product_service(db_session, product_data)


def test_get_product_service(db_session):
    category = create_category(db_session, {
        "name": "Cold Drinks",
        "description": "Cold beverages"
    })

    product_data = {
        "name": "Iced Coffee",
        "description": "Cold coffee",
        "price": Decimal("40.00"),
        "is_available": True,
        "category_id": category.id
    }

    created_product = create_product_service(db_session, product_data)

    found_product = get_product_service(db_session, created_product.id)

    assert found_product.id == created_product.id
    assert found_product.name == "Iced Coffee"


def test_get_product_not_found(db_session):
    with pytest.raises(ValueError, match="Product not found"):
        get_product_service(db_session, 9999)


def test_get_products_by_category_service(db_session):
    category = create_category(db_session, {
        "name": "Pastries",
        "description": "Baked goods"
    })

    product_data = {
        "name": "Croissant",
        "description": "Butter croissant",
        "price": Decimal("25.00"),
        "is_available": True,
        "category_id": category.id
    }

    create_product_service(db_session, product_data)

    found_products = get_products_by_category_service(
        db_session, category.id
    )

    assert len(found_products) == 1
    assert found_products[0].name == "Croissant"


def test_get_products_by_invalid_category(db_session):
    with pytest.raises(ValueError, match="Category does not exist"):
        get_products_by_category_service(db_session, 9999)


def test_get_all_products_service(db_session):
    category = create_category(db_session, {
        "name": "Bakery",
        "description": "Bakery products"
    })

    product_one = {
        "name": "Muffin",
        "description": "Chocolate muffin",
        "price": Decimal("20.00"),
        "is_available": True,
        "category_id": category.id
    }

    product_two = {
        "name": "Brownie",
        "description": "Chocolate brownie",
        "price": Decimal("30.00"),
        "is_available": True,
        "category_id": category.id
    }

    create_product_service(db_session, product_one)
    create_product_service(db_session, product_two)

    found_products = get_all_products_service(db_session)

    assert len(found_products) == 2

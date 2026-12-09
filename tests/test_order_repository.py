
from decimal import Decimal

from app.repositories.order_repository import create_order, get_order_by_id, get_order_by_number, get_all_orders
from app.repositories.user_repository import create_user


def test_create_order(db_session):
    user_data = {
        "username": "testcashier",
        "email": "cashier@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-001",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("85.00")
    }

    created_order = create_order(db_session, order_data)

    assert created_order.id is not None
    assert created_order.order_number == "ORD-001"
    assert created_order.user_id == created_user.id
    assert created_order.status == "pending"
    assert created_order.total_amount == Decimal("85.00")

def test_get_order_by_id(db_session):
    user_data = {
        "username": "testcashier2",
        "email": "cashier2@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-001",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("85.00")
    }

    created_order = create_order(db_session, order_data)

    found_order = get_order_by_id(db_session, created_order.id)

    assert found_order is not None
    assert found_order.id is not None
    assert found_order.order_number == "ORD-001"
    assert found_order.user_id == created_user.id
    assert found_order.status == "pending"

def test_get_order_by_number(db_session):
    user_data = {
        "username": "testcashier3",
        "email": "cashier3@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-001",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("85.00")
    }

    created_order = create_order(db_session, order_data)

    found_order = get_order_by_number(db_session, created_order.order_number)

    assert found_order is not None
    assert found_order.id is not None
    assert found_order.order_number == "ORD-001"
    assert found_order.user_id == created_user.id

def test_get_all_orders(db_session):
    user_data = {
        "username": "testcashier4",
        "email": "cashier4@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    first_order_data = {
        "order_number": "ORD-001",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("85.00")
    }

    second_order_data = {
        "order_number": "ORD-002",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("85.00")
    }

    first_order = create_order(db_session, first_order_data)
    second_order = create_order(db_session, second_order_data)

    orders = get_all_orders(db_session)

    assert isinstance(orders, list)
    assert first_order.id in [order.id for order in orders]
    assert second_order.id in [order.id for order in orders]
    

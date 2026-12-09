from decimal import Decimal

from app.repositories.payment_repository import create_order
from app.repositories.order_repository import create_order
from app.repositories.user_repository import create_user

def test_create_payment(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",\
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-001",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("40.00")
    }

    created_order = create_order(db_session, order_data)

    assert created_order.id is not None
    assert created_order.order_number == "ORD-001"
    assert created_order.user_id == created_user.id
    assert created_order.status == "pending"
    assert created_order.total_amount == Decimal("20.00")

    

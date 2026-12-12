from decimal import Decimal

from app.repositories.payment_repository import create_payment, get_payment_by_id, get_payment_by_order, get_all_payments
from app.repositories.order_repository import create_order
from app.repositories.user_repository import create_user

def test_create_payment(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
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

    payment_data = {
        "order_id": created_order.id,
        "amount":Decimal("20.00"),
        "payment_method": "cash",
        "payment_status": "pending"
    }

    created_payment = create_payment(db_session, payment_data)

    assert created_payment.id is not None
    assert created_payment.order_id == created_order.id
    assert created_payment.amount == Decimal("20.00")
    assert created_payment.payment_method == "cash"
    assert created_payment.payment_status == "pending"

def test_get_payment_by_id(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-002",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("70.00")
    }

    created_order = create_order(db_session, order_data)

    payment_data = {
        "order_id": created_order.id,
        "amount": Decimal("70.00"),
        "payment_method": "cash",
        "payment_status": "pending"
    }

    created_payment = create_payment(db_session, payment_data)

    found_payment = get_payment_by_id(db_session, created_payment.id)

    assert found_payment is not None
    assert found_payment.id is not None
    assert found_payment.order_id == created_order.id
    assert found_payment.amount == Decimal("70.00")
    assert found_payment.payment_method == "cash"
    assert found_payment.payment_status == "pending"

def test_get_payment_by_order(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-003",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("70.00")
    }

    created_order = create_order(db_session, order_data)

    payment_data_1 = {
        "order_id": created_order.id,
        "amount": Decimal("70.00"),
        "payment_method": "cash",
        "payment_status": "pending"
    }

    payment_data_2 = {
        "order_id": created_order.id,
        "amount": Decimal("100.00"),
        "payment_method": "card",
        "payment_status": "pending"
    }


    created_payment_1 = create_payment(db_session, payment_data_1)
    created_payment_2 = create_payment(db_session, payment_data_2)

    found_payments = get_payment_by_order(db_session, created_order.id)

    assert len(found_payments) == 2
    assert created_payment_1.id in [payment.id for payment in found_payments]
    assert created_payment_2.id in [payment.id for payment in found_payments]

def test_get_all_payments(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-003",
        "user_id": created_user.id,
        "status": "pending",
        "total_amount": Decimal("70.00")
    }

    created_order = create_order(db_session, order_data)

    payment_data_1 = {
        "order_id": created_order.id,
        "amount": Decimal("70.00"),
        "payment_method": "cash",
        "payment_status": "pending"
    }

    payment_data_2 = {
        "order_id": created_order.id,
        "amount": Decimal("100.00"),
        "payment_method": "card",
        "payment_status": "pending"
    }

    created_payment_1 = create_payment(db_session, payment_data_1)
    created_payment_2 = create_payment(db_session, payment_data_2)

    payments = get_all_payments(db_session)

    assert isinstance(payments, list)
    assert created_payment_1.id in [payment.id for payment in payments]
    assert created_payment_2.id in [payment.id for payment in payments]



    







    



from decimal import Decimal

from app.repositories.refund_repository import create_refund, get_refund_by_id, get_refunds_by_payment, get_refunds_by_status, get_all_refunds
from app.repositories.payment_repository import create_payment
from app.repositories.order_repository import create_order
from app.repositories.user_repository import create_user

def test_create_refund(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-REF-001",
        "user_id": created_user.id,
        "status": "completed",
        "total_amount": Decimal("100.00")
    }

    created_order = create_order(db_session, order_data)

    payment_data = {
        "order_id": created_order.id,
        "amount": Decimal("100.00"),
        "payment_method": "cash",
        "payment_status": "completed"
    }

    created_payment = create_payment(db_session, payment_data)

    refund_data = {
        "payment_id": created_payment.id,
        "amount": Decimal("30.00"),
        "refund_method": None,
        "reason": "Incorrect order",
        "requested_by": created_user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    created_refund = create_refund(db_session, refund_data)

    assert created_refund.id is not None
    assert created_refund.payment_id == created_payment.id
    assert created_refund.amount == Decimal("30.00")
    assert created_refund.reason == "Incorrect order"
    assert created_refund.requested_by == created_user.id
    assert created_refund.approved_by is None
    assert created_refund.refund_status == "pending"

def test_get_refund_by_id(db_session):
    user_data = {
        "username": "testcashier1",
        "email": "cashier1@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-REF-001",
        "user_id": created_user.id,
        "status": "completed",
        "total_amount": Decimal("100.00")
    }

    created_order = create_order(db_session, order_data)

    payment_data = {
        "order_id": created_order.id,
        "amount": Decimal("100.00"),
        "payment_method": "cash",
        "payment_status": "completed"
    }

    created_payment = create_payment(db_session, payment_data)

    refund_data = {
        "payment_id": created_payment.id,
        "amount": Decimal("30.00"),
        "refund_method": None,
        "reason": "Incorrect order",
        "requested_by": created_user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    created_refund = create_refund(db_session, refund_data)

    found_refund = get_refund_by_id(db_session, created_refund.id)

    assert found_refund.id is not None
    assert found_refund.payment_id == created_payment.id
    assert found_refund.amount == Decimal("30.00")
    assert found_refund.reason == "Incorrect order"
    assert found_refund.requested_by == created_user.id
    assert found_refund.approved_by is None
    assert found_refund.refund_status == "pending"

def test_get_refunds_by_payment(db_session):
    user_data = {
        "username": "cashier_payment",
        "email": "cashier_payment@example.com",
        "password_hash": "fake-password",
        "role": "cashier",
        "is_active": True
    }

    user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-REF-003",
        "user_id": user.id,
        "status": "completed",
        "total_amount": Decimal("100.00")
    }

    order = create_order(db_session, order_data)

    payment_data = {
        "order_id": order.id,
        "amount": Decimal("100.00"),
        "payment_method": "cash",
        "payment_status": "completed"
    }

    payment = create_payment(db_session, payment_data)

    refund_one = {
        "payment_id": payment.id,
        "amount": Decimal("20.00"),
        "refund_method": None,
        "reason": "Incorrect drink",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    refund_two = {
        "payment_id": payment.id,
        "amount": Decimal("30.00"),
        "refund_method": None,
        "reason": "Missing item",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    create_refund(db_session, refund_one)
    create_refund(db_session, refund_two)

    found_refunds = get_refunds_by_payment(db_session, payment.id)

    assert len(found_refunds) == 2
    assert all(refund.payment_id == payment.id for refund in found_refunds)

def test_get_refunds_by_status(db_session):
    user_data = {
        "username": "cashier_status",
        "email": "cashier_status@example.com",
        "password_hash": "fake-password",
        "role": "cashier",
        "is_active": True
    }

    user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-REF-004",
        "user_id": user.id,
        "status": "completed",
        "total_amount": Decimal("100.00")
    }

    order = create_order(db_session, order_data)

    payment_data = {
        "order_id": order.id,
        "amount": Decimal("100.00"),
        "payment_method": "card",
        "payment_status": "completed"
    }

    payment = create_payment(db_session, payment_data)

    refund_one = {
        "payment_id": payment.id,
        "amount": Decimal("20.00"),
        "refund_method": None,
        "reason": "Incorrect drink",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    refund_two = {
        "payment_id": payment.id,
        "amount": Decimal("30.00"),
        "refund_method": None,
        "reason": "Missing item",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "approved"
    }

    create_refund(db_session, refund_one)
    create_refund(db_session, refund_two)

    found_refunds = get_refunds_by_status(db_session, "pending")

    assert len(found_refunds) == 1
    assert found_refunds[0].refund_status == "pending"
    assert found_refunds[0].reason == "Incorrect drink"

def test_get_all_refunds(db_session):
    user_data = {
        "username": "cashier_all",
        "email": "cashier_all@example.com",
        "password_hash": "fake-password",
        "role": "cashier",
        "is_active": True
    }

    user = create_user(db_session, user_data)

    order_data = {
        "order_number": "ORD-REF-005",
        "user_id": user.id,
        "status": "completed",
        "total_amount": Decimal("100.00")
    }

    order = create_order(db_session, order_data)

    payment_data = {
        "order_id": order.id,
        "amount": Decimal("100.00"),
        "payment_method": "cash",
        "payment_status": "completed"
    }

    payment = create_payment(db_session, payment_data)

    refund_one = {
        "payment_id": payment.id,
        "amount": Decimal("20.00"),
        "refund_method": None,
        "reason": "Incorrect drink",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "pending"
    }

    refund_two = {
        "payment_id": payment.id,
        "amount": Decimal("30.00"),
        "refund_method": None,
        "reason": "Missing item",
        "requested_by": user.id,
        "approved_by": None,
        "refund_status": "approved"
    }

    create_refund(db_session, refund_one)
    create_refund(db_session, refund_two)

    found_refunds = get_all_refunds(db_session)

    assert len(found_refunds) == 2
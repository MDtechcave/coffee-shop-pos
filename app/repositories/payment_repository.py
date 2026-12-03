from sqlalchemy.orm import Session
from app.models.payment import Payment

#Saving a Payment
def create_payment(db: Session, payment_data: dict):
    new_payment = Payment(**payment_data)
    
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment

#Finding payment by Id
def get_payment_by_id(db: Session, payment_id: int):
    return db.query(Payment).filter(Payment.id == payment_id).first()

#Retrieve Payments belonging to an order
def get_payment_by_order(db: Session, order_id: int):
    return db.query(Payment).filter(Payment.order_id == order_id).first()

#Retrieve all payments
def get_all_payments(db: Session):
    return db.query(Payment).all()
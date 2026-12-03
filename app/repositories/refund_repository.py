from sqlalchemy.orm import Session
from app.models.refund import Refund

#Saving a refund request
def create_refund(db: Session, refund_data: dict):
    new_refund = Refund(**refund_data)

    db.add(new_refund)
    db.commit()
    db.refresh(new_refund)

    return new_refund

#Finding Refunds By Id
def get_refund_by_id(db: Session, refund_id: int):
    return db.query(Refund).filter(Refund.id == refund_id).first()

#Retrieve refunds associated by payment
def get_refunds_by_payment(db: Session, payment_id: int):
    return db.query(Refund).filter(Refund.payment_id == payment_id).all()

#Retrieve refunds by particular status
def get_refunds_by_status(db: Session, status: str):
    return db.query(Refund).filter(Refund.refund_status == status).all()

#Retrieve all Refunds
def get_all_refunds(db: Session):
    return db.query(Refund).all()
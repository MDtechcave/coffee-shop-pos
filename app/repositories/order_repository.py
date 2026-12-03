from sqlalchemy.orm import Session
from app.models.order import Order

#Creating a new order
def create_order(db:Session, order_data: dict):
    new_order = Order(**order_data)

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

#Finding an order by ID
def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()
    
#Finding an order by number
def get_order_by_number(db: Session, order_number: str):
    return db.query(Order).filter(Order.order_number == order_number).first()

#Retrieve all orders
def get_all_orders(db: Session):
    return db.query(Order).all()




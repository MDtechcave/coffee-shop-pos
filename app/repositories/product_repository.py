from sqlalchemy.orm import Session
from app.models.product import Product

#Creating a new product

def create_product(db: Session, product_data: dict):
    new_product = Product(**product_data)

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

#Finding product by ID

def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

#Retrieve products belonging to a category
def get_product_by_category(db: Session, category_id: str):
    return db.query(Product).filter(Product.category.id == category_id).first()

#Retrieve all products
def get_all_products(db:Session):
    return db.query(Product).all()
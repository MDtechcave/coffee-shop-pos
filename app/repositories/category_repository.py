
from sqlalchemy.orm import Session

from app.models.category import Category


# Creating a new category
def create_category(db: Session, category_data: dict):
    new_category = Category(**category_data)

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


# Finding a category by ID
def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()


# Finding a category by name
def get_category_by_name(db: Session, name: str):
    return db.query(Category).filter(Category.name == name).first()


# Retrieve all categories
def get_all_categories(db: Session):
    return db.query(Category).all()

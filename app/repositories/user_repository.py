from sqlalchemy.orm import Session 
from app.models.user import User

#Finding a user using their email addresses
def get_user_by_email(db: Session, email:str):
    return db.query(User).filter(User.email == email).first()

#Finding a User using their ID
def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

#Retrieve all users
def get_all_users(db: Session):
    return db.query(User).all()

#Create a new user
def create_user(db: session, user_data: dict):
    new_user = User(**user_data)\

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return(new_user)


from app.repositories.user_repository import create_user, get_user_by_email, get_user_by_id, get_all_users


def test_create_user(db_session):
    user_data = {
        "username": "testcashier",
        "email": "cashier@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    user = create_user(db_session, user_data)

    assert user.id is not None
    assert user.username == "testcashier"
    assert user.email == "cashier@example.com"
    assert user.role == "cashier"
    assert user.is_active is True

def test_get_user_by_email(db_session):
    user_data = {
        "username": "testcashier",
        "email": "cashier@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    # First, create a user in the database
    create_user(db_session, user_data)

    # Now retrieve that user using their email
    user = get_user_by_email(db_session, "cashier@example.com")

    # Check that the correct user was returned
    assert user is not None
    assert user.email == "cashier@example.com"
    assert user.username == "testcashier"

def test_get_user_by_id(db_session):
    user_data = {
        "username": "testcashier",
        "email": "cashier@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)
    
    found_user = get_user_by_id(db_session, created_user.id)
    
    assert found_user is not None
    assert found_user.id == created_user.id
    assert found_user.username == created_user.username

def test_get_all_users(db_session):
    user_data = {
        "username": "testcashier",
        "email": "cashier@example.com",
        "password_hash": "fake-hashed-password",
        "role": "cashier",
        "is_active": True
    }

    created_user = create_user(db_session, user_data)
    
    users = get_all_users(db_session)

    assert isinstance(users, list)
    assert created_user.id in [user.id for user in users]

    





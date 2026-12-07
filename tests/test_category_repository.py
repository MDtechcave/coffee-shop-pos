from app.repositories.category_repository import create_category, get_category_by_id, get_category_by_name, get_all_categories

def test_create_category(db_session):
    category_data = {
        "name": "Hot Drinks",
        "description": "Hot coffee and tea beverages"
    }

    category = create_category(db_session, category_data)

    assert category.id is not None
    assert category.name == "Hot Drinks"
    assert category.description == "Hot coffee and tea beverages"

def test_get_category_by_id(db_session):
    category_data = {
        "name": "Hot Drinks",
        "description": "Hot coffee and tea beverages"
    }

    created_category = create_category(db_session, category_data)

    found_category = get_category_by_id(db_session, created_category.id)

    assert found_category is not None
    assert found_category.id == created_category.id
    assert found_category.name == created_category.name

def test_get_category_by_name(db_session):
    category_data = {
        "name": "Hot Drinks",
        "description": "Hot coffee and tea beverages"
    }

    created_category = create_category(db_session, category_data)

    category = get_category_by_name(db_session, created_category.name)

    assert category.id is not None
    assert category is not None
    assert category.name == created_category.name

def test_get_all_categories(db_session):
    category_data = {
        "name": "Hot Drinks",
        "description": "Hot coffee and tea beverages"
    }

    created_category = create_category(db_session, category_data)

    categories = get_all_categories(db_session)

    assert isinstance(categories, list)
    assert created_category.id in [category.id for category in categories]


    





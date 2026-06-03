from app import app, get_db_connection, landing_page_greeting
from db import get_coins

def test_route_endpoint_is_available():
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200

def test_landing_page_greeting_returns_welcome_message():
    result = landing_page_greeting()
    assert "Hello, welcome to my app" in result

def test_database_connection_can_be_created():
    connection = get_db_connection()
    assert connection is not None

def test_database_cursor_can_be_created():
    connection = get_db_connection()
    cursor = connection.cursor()
    assert cursor is not None

def test_get_coins_endpioint_is_available():
    with app.test_client() as client:
        response = client.get("/coins")
        assert response.status_code == 200

def test_database_return_coin():
    db_coin = get_coins()
    assert db_coin

# def test_coins_route_can_access_db():
#     result = get_coins()
#     with app.test_client() as client:
#         response = client.get("/coins")
#         for row in result:
#             assert row in response.text



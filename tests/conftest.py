
#Import necessary packages for testing purposes
import pytest
#Allow for a mock connection to the PostgreSQL database
from unittest.mock import MagicMock
from app import app as flask_app

#Create a test application fixture
@pytest.fixture
def app():
    # Configure the Flask application for testing
    flask_app.config.update({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SECRET_KEY": "test_secret_key"
    })

    # Yield the Flask application for testing
    yield flask_app


#Create a simulated web browser for HTTP requests
@pytest.fixture
def client(app):
    return app.test_client()


#Create a mock database connection for testing
@pytest.fixture
def mock_db(monkeypatch):

    #Create a fake PostgreSQL connection
    mock_conn = MagicMock()

    #Create a fake database cursor
    mock_cursor = MagicMock()

    #Return the mock cursor when a cursor is requested
    mock_conn.cursor.return_value = mock_cursor

    #Replace the actual database connection with the mock connection
    monkeypatch.setattr(
        "app.routes.db_connect",
        lambda: mock_conn
    )

    return mock_cursor

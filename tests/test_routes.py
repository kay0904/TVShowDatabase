#Import necessary packages for testing purposes
import pytest
from werkzeug.security import generate_password_hash, check_password_hash

#Test method for the TV Show Database homepage
def test_index_page(client):

    response = client.get('/index')
    
    assert response.status_code == 200
    assert b"TV Show Database" in response.data
    
    
#Test method for the TV Show Database about us page
def test_aboutus_page(client):

    response = client.get('/aboutus')
    
    assert response.status_code == 200
    assert b"TV Show Database" in response.data


#Test method for loading the login page
def test_login_page_loads(client):

    response = client.get("/login")
    
    assert response.status_code == 200
    assert b"Sign In" in response.data
    
#Test method for checking if the registration feature works
def test_register_success(client, mock_db):
    # Simulate that the username and email do not already exist
    mock_db.fetchone.return_value = None

    response = client.post(
        "/register",
        data={
            "username": "Jane",
            "email": "jane@example.com",
            "confirmemail": "jane@example.com",
            "password": "secretpassword",
            "confirmpassword": "secretpassword"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Registration successful!" in response.data

    # Check that the user was inserted into the database
    assert mock_db.execute.call_count == 2

    # Check that the inserted password is hashed
    inserted_data = mock_db.execute.call_args_list[1][0][1]
    assert check_password_hash(inserted_data[3], "secretpassword")

#Test that registration is rejected when the password and confirmation password do not match.    
def test_register_mismatch(client, mock_db):
    response = client.post(
        "/register",
        data={
            "username": "Jane",
            "email": "jane@example.com",
            "confirmemail": "jane@example.com",
            "password": "secretpassword",
            "confirmpassword": "differentpassword"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Passwords do not match" in response.data

#Test that registration is rejected when the email and confirmation email do not match.
def test_register_email_mismatch(client, mock_db):
    response = client.post(
        "/register",
        data={
            "username": "Jane",
            "email": "jane@example.com",
            "confirmemail": "different@example.com",
            "password": "secretpassword",
            "confirmpassword": "secretpassword"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Email addresses do not match" in response.data


#Test method for checking if the login feature works
def test_login_success(client, mock_db):
    # Simulate the database returning a user ID and hashed password
    hashed_pw = generate_password_hash("secretpassword")
    mock_db.fetchone.return_value = ("user123", hashed_pw)

    response = client.post(
        "/login",
        data={
            "username": "Jane",
            "password": "secretpassword"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Logged in successfully!" in response.data
    with client.session_transaction() as test_session:
        assert test_session["user_id"] == "user123"

#Test method for checking an incorrect login password
def test_login_invalid_password(client, mock_db):

    hashed_pw = generate_password_hash("secretpassword")
    mock_db.fetchone.return_value = ("user123",hashed_pw)

    response = client.post(
        "/login",
        data={
            "username": "Jane",
            "password": "wrongpassword"
        },
        follow_redirects=True
    )
    
    assert response.status_code == 200
    assert b"Invalid username or password." in response.data
    with client.session_transaction() as test_session:
        assert "user_id" not in test_session

#Test method for checking an unknown user login
def test_login_unknown_user(client, mock_db):
    mock_db.fetchone.return_value = None
    response = client.post(
        "/login",
        data={
            "username": "Jane",
            "password": "wrongpassword"
        },
        follow_redirects=True
    )
    
    assert response.status_code == 200
    assert b"Invalid username or password." in response.data


#Test method for checking the logout feature
def test_logout(client):
    with client.session_transaction() as test_session:
        test_session["user_id"] = "Jane"
        
    response = client.get("/logout", follow_redirects=True)
    
    assert response.status_code == 200
    assert b"You have been logged out." in response.data
    with client.session_transaction() as test_session:
        assert "user_id" not in test_session

#Test method for loading the TV show search page
def test_search_page_loads(client, mock_db):
    mock_db.fetchall.return_value = []
    
    response = client.get("/search")
    
    assert response.status_code == 200


#Test method for searching for a TV show
def test_search_tv_show(client, mock_db):
    # Simulate the database returning a TV show
    mock_db.fetchall.return_value = [
        ("Breaking Bad", "Drama", "2008-01-20",
         5, 62, 9.5, "Bryan Cranston", False)
    ]
    
    # Submit a search for Breaking Bad
    response = client.get(
        "/search",
        query_string={"search": "Breaking Bad"}
    )

    # Check that the search page loads successfully
    assert response.status_code == 200

    # Check that the database search was executed
    mock_db.execute.assert_called_once()

    # Check that the correct search term was used
    assert "Breaking Bad" in str(mock_db.execute.call_args)

    # Check that the TV show appears in the results
    assert b"Breaking Bad" in response.data


#Test method for handling a search with no results
def test_search_no_results(client, mock_db):

    mock_db.fetchall.return_value = []

    response = client.get(
        "/search",
        query_string={"search": "Unknown Show"}
    )

    assert response.status_code == 200
    assert b"No TV shows found." in response.data


#Test method for adding a new TV show
def test_add_tv_show(client, mock_db):

    response = client.post(
        "/addtvshow",
        data={
            "title": "Friends",
            "genre": "Comedy",
            "release_date": "1994-09-22",
            "seasons": "10",
            "episodes": "236",
            "rating": "8.9",
            "cast_member": "Jennifer Aniston"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"TV show added successfully!" in response.data

    # Check that the database insert was executed
    mock_db.execute.assert_called_once()


#Test method for loading the payment page
def test_payment_page_loads(client, mock_db):

    mock_db.fetchall.return_value = [
        ("12345", "Friends")
    ]

    response = client.get("/payment")

    assert response.status_code == 200
    assert b"Payment Options" in response.data


#Test method for checking a successful simulated payment
def test_payment_success(client, mock_db):

    # Simulate a payment without a logged-in user
    response = client.post(
        "/payment",
        data={
            "subscription": "Monthly Premium",
            "show_id": "12345"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Payment successful!" in response.data

    #Check that the payment was inserted into the database
    assert any(
    "INSERT INTO payments" in call.args[0]
    for call in mock_db.execute.call_args_list
)


#Test method for checking an invalid subscription
def test_payment_invalid_subscription(client, mock_db):

    # Simulate the database returning no TV shows
    mock_db.fetchall.return_value = []

    response = client.post(
        "/payment",
        data={
            "subscription": "Invalid Subscription",
            "show_id": "12345"
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Please select a valid subscription." in response.data

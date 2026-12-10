#import render_template function and redirect functions from flask
from flask import render_template, redirect, session, flash, request, url_for
#import app variable from app package
from app import app
#import LoginForm class from out forms.py file
from app.forms import LoginForm
from app.forms import RegisterForm
#import psycopg2 to connect to database
import psycopg2
import os
#import encryption to hash passwords and compare during user login
from werkzeug.security import check_password_hash, generate_password_hash
#Import to generate unique IDs for each TV show added to the database.
import uuid

#create an assocation for the URL /
@app.route('/')

#Create the index page to display intro text
@app.route('/index')
def index():
    return render_template('index.html', title='Home')
      
#Create the About us page to display intro text
@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html', title='About Us')
   
# Route for searching TV shows
@app.route('/search')
def search():

    # Get the title and genre entered by the user
    search_title = request.args.get('search', '')
    genre = request.args.get('genre', '')

    # Connect to PostgreSQL
    conn = db_connect()
    cur = conn.cursor()

    # Search for matching TV shows
    sql = """SELECT title, genre, release_date, seasons,
                    episodes, rating, cast_member, premium_info
             FROM tv_shows
             WHERE title ILIKE %s"""

    params = ['%' + search_title + '%']

    # Filter by genre if selected
    if genre:
        sql += " AND genre = %s"
        params.append(genre)

    # Execute query and retrieve results
    cur.execute(sql, params)
    shows = cur.fetchall()

    # Close database connection
    cur.close()
    conn.close()

    # Display search results
    return render_template('search.html', title='Search', shows=shows)


#create an association for add show
@app.route('/addtvshow', methods=['GET', 'POST'])
def add_show():

    if request.method == 'POST':
        show_id = str(uuid.uuid4())

        # Get the TV show details entered by the user
        title = request.form.get('title')
        genre = request.form.get('genre')
        release_date = request.form.get('release_date')
        seasons = request.form.get('seasons')
        episodes = request.form.get('episodes')
        rating = request.form.get('rating')
        cast_member = request.form.get('cast_member')

        # Connect to PostgreSQL
        conn = db_connect()
        cur = conn.cursor()

         # Insert the new TV show into the database
        sql = """INSERT INTO tv_shows
                 (show_id, title, genre, release_date, seasons,
                  episodes, rating, cast_member, premium_info)
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""

        cur.execute(sql, (
            show_id, title, genre, release_date, seasons,
            episodes, rating, cast_member, False
        ))

        conn.commit()

        # Close database connection
        cur.close()
        conn.close()

        flash("TV show added successfully!")
        return redirect(url_for('add_show'))

    return render_template('add_show.html', title='Add TV Show')



# Create an association for payment
@app.route('/payment', methods=['GET', 'POST'])
def payment():

    # Set the subscription prices
    subscription_prices = {
        'Monthly Basic': 1.99,
        'Monthly Premium': 4.99,
        ''Two Months Premium': 9.99
    }

    # Process the payment form
    if request.method == 'POST':

        subscription = request.form.get('subscription')
        show_id = request.form.get('show_id')

        # Check the selected subscription
        if subscription not in subscription_prices:
            flash("Please select a valid subscription.")
            return redirect(url_for('payment'))

        amount = subscription_prices[subscription]
        payment_id = str(uuid.uuid4())
        user_id = session.get('user_id')

        # Connect to PostgreSQL
        conn = db_connect()
        cur = conn.cursor()

        # Insert the payment into the database
        sql = """INSERT INTO payments
                 (payment_id, user_id, show_id, amount,
                  payment_date, payment_status)
                 VALUES (%s, %s, %s, %s, CURRENT_DATE, %s)"""

        cur.execute(sql, (
            payment_id, user_id, show_id,
            amount, 'Successful'
        ))

        conn.commit()

        # Close database connection
        cur.close()
        conn.close()

        flash("Payment successful!")
        return redirect(url_for('payment'))

    # Retrieve TV shows for the dropdown
    conn = db_connect()
    cur = conn.cursor()

    cur.execute("SELECT show_id, title FROM tv_shows")
    shows = cur.fetchall()

    # Close database connection
    cur.close()
    conn.close()

    return render_template('payment.html',title='Payment',shows=shows)

    
#Create an association for register
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():

        # Check that the email addresses match
        if form.email.data != form.confirmemail.data:
            flash("Email addresses do not match.")
            return render_template('register.html', title="Sign up", form=form)

        # Check that the passwords match
        if form.password.data != form.confirmpassword.data:
            flash("Passwords do not match.")
            return render_template('register.html', title="Sign up", form=form)

        username = form.username.data
        email = form.email.data
        password = form.password.data

        # Connect to PostgreSQL
        conn = db_connect()
        cur = conn.cursor()

        # Check whether the username or email already exists
        cur.execute(
            "SELECT userid FROM users WHERE username = %s OR email = %s",
            (username, email)
        )

        existing_user = cur.fetchone()

        if existing_user:
            cur.close()
            conn.close()
            flash("Username or email already exists.")
            return render_template('register.html', title="Sign up", form=form)

        # Generate a unique user ID
        user_id = str(uuid.uuid4())

        # Hash the password before storing it
        hashed_password = generate_password_hash(password)

        # Insert the new user into the database
        sql = """INSERT INTO users
                 (userid, username, email, password, account_type)
                 VALUES (%s, %s, %s, %s, %s)"""

        cur.execute(sql, (user_id,username,email,hashed_password,'User'))

        conn.commit()

        cur.close()
        conn.close()

        flash("Registration successful! Please log in.")
        return redirect(url_for('login'))

    return render_template('register.html', title="Sign up", form=form)


#Create an association for the URL /login
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data

        # Connect to PostgreSQL
        conn = db_connect()
        cur = conn.cursor()

        # Retrieve the user ID and hashed password
        sql = "SELECT userid, password FROM users WHERE username = %s"
        cur.execute(sql, (username,))

        user_data = cur.fetchone()

        cur.close()
        conn.close()

        # Verify the entered password against the stored hash
        if user_data and check_password_hash(user_data[1], password):
            session["user_id"] = user_data[0]
            flash("Logged in successfully!")
            return redirect(url_for('index'))
        else:
            flash("Invalid username or password.")

    return render_template('login.html', title="Sign In", form=form)
    
#create an assocation for logout 
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("index"))
    
#create the database connection
def db_connect():

    #Retrieve database_url from docker-compose if running in docker container.
    database_url = os.environ.get("DATABASE_URL")

    #If running through docker and database url is available 
    if database_url:
        return psycopg2.connect(database_url)
        
    #if running locally outside of docker
    return psycopg2.connect(
        database="tvshow",
        user="postgres",
        password=os.environ["DB_PASSWORD"],
        host="localhost",
        port="5432"
    )

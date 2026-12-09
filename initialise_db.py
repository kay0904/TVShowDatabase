# Import packages to connect to PostgreSQL database
import os
import psycopg2

# Connect to the database
# Use Docker connection if DATABASE_URL is available.
# Otherwise, use the local PostgreSQL connection.

database_url = os.environ.get("DATABASE_URL")

if database_url:
    conn = psycopg2.connect(database_url)
    print("Connected to Docker PostgreSQL database!")
else:
    conn = psycopg2.connect(
        database="tvshow",
        user="postgres",
        password=os.environ["DB_PASSWORD"],
        host="localhost",
        port="5432"
    )
    print("Connected to local PostgreSQL database!")

# Create a cursor/pointer
cur = conn.cursor()

# Create users table
sql = """
CREATE TABLE IF NOT EXISTS users (
    userid VARCHAR(50) NOT NULL PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL,
    password VARCHAR(200) NOT NULL,
    account_type VARCHAR(40) NOT NULL
);
"""
cur.execute(sql)

# Create TV Shows table
sql = """
CREATE TABLE IF NOT EXISTS tv_shows (
    show_id VARCHAR(50) NOT NULL PRIMARY KEY,
    genre VARCHAR(50),
    title VARCHAR(50),
    release_date DATE,
    seasons INTEGER,
    episodes INTEGER,
    rating FLOAT,
    cast_member VARCHAR(50),
    premium_info BOOLEAN
);
"""
cur.execute(sql)

# Create Payments table
sql = """
CREATE TABLE IF NOT EXISTS payments (
    payment_id VARCHAR(50) NOT NULL PRIMARY KEY,
    user_id VARCHAR(50),
    show_id VARCHAR(50),
    amount DECIMAL(10,2),
    payment_date DATE,
    payment_status VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES users(userid),
    FOREIGN KEY (show_id) REFERENCES tv_shows(show_id)
);
"""
cur.execute(sql)

# Commit the SQL statements
conn.commit()

# Close cursor and connection
cur.close()
conn.close()

print("Database tables created successfully!")


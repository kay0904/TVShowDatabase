# Import packages
import os
import psycopg2
import csv
from werkzeug.security import generate_password_hash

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

# Create a cursor
cur = conn.cursor()

# Store the CSV file paths
path = "./data/"
csv_file_users = path + "users.csv"
csv_file_tvshows = path + "tvshow.csv"
csv_file_payments = path + "payments.csv"

try:
    # Insert users
    counter = 1

    with open(csv_file_users, newline="", encoding="utf-8") as csvfile:
        dataReader = csv.reader(csvfile, delimiter=",")

        for row in dataReader:
            pk = "u" + str(counter)
            counter += 1

            hashed_password = generate_password_hash(row[2])

            cur.execute("""
                INSERT INTO users
                (userid, username, email, password, account_type)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (userid) DO NOTHING;
            """, (
                pk,
                row[0],
                row[1],
                hashed_password,
                row[3]
            ))

    # Insert TV shows
    counter = 1

    with open(csv_file_tvshows, newline="", encoding="utf-8") as csvfile:
        dataReader = csv.reader(csvfile, delimiter=",")

        for row in dataReader:
            pk = "s" + str(counter)
            counter += 1

            cur.execute("""
                INSERT INTO tv_shows
                (show_id, genre, title, release_date, seasons,
                 episodes, rating, cast_member, premium_info)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (show_id) DO NOTHING;
            """, (
                pk,
                row[0],
                row[1],
                row[2],
                int(row[3]),
                int(row[4]),
                float(row[5]),
                row[6],
                row[7].strip().lower() == "true"
            ))

    # Insert payments
    counter = 1

    with open(csv_file_payments, newline="", encoding="utf-8") as csvfile:
        dataReader = csv.reader(csvfile, delimiter=",")

        for row in dataReader:
            pk = "p" + str(counter)
            counter += 1

            cur.execute("""
                INSERT INTO payments
                (payment_id, user_id, show_id, amount,
                 payment_date, payment_status)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (payment_id) DO NOTHING;
            """, (
                pk,
                row[0],
                row[1],
                row[2],
                row[3],
                row[4]
            ))

    # Commit the SQL statements
    conn.commit()

    print("Database populated successfully!")

except Exception:
    conn.rollback()
    raise

finally:
    cur.close()
    conn.close()


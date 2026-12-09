
SELECT current_database();

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public';

SELECT * FROM users;
SELECT * FROM tv_shows;
SELECT * FROM payments;

CREATE TABLE users (
    userid VARCHAR(50) NOT NULL PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(50) NOT NULL,
    password VARCHAR(200) NOT NULL,
    account_type VARCHAR(40) NOT NULL
);
CREATE TABLE tv_shows (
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
CREATE TABLE payments (
    payment_id VARCHAR(50) NOT NULL PRIMARY KEY,
    user_id VARCHAR(50),
    show_id VARCHAR(50),
    amount DECIMAL(10,2),
    payment_date DATE,
    payment_status VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES users(userid),
    FOREIGN KEY (show_id) REFERENCES tv_shows(show_id)
);

ALTER TABLE payments
ALTER COLUMN user_id DROP NOT NULL;
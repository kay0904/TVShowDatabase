# TVShowDatabase

## Project Description

TV Show Database is a web application developed using Python, Flask and PostgreSQL. The application allows users to register and log in, search for TV shows, view information about shows and add new TV shows to the database. It also includes payment functionality for accessing premium features.

The project was developed as part of the INFO8021 DevOps Strategy and Automation module at Munster Technological University (MTU).

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Jinja2
- PostgreSQL
- pgAdmin 4
- GitHub
- GitHub Actions
- Docker
- Pytest
- YAML

## Website Features

- **Home:** Introduces the application and its features.
- **About Us:** Provides information about the application.
- **Register:** Allows new users to create an account.
- **Login:** Allows registered users to log in securely.
- **Search TV Shows:** Allows users to search for TV shows by title or genre using records stored in PostgreSQL.
- **Add TV Show:** Allows TV shows to be added to the database.
- **Payments:** Provides payment functionality for premium access.

## Database

The PostgreSQL database contains three tables:

- **Users:** Stores registered user account information, including securely hashed passwords.
- **TV_Shows:** Stores TV show information, including title, genre, release date, seasons, episodes and rating.
- **Payments:** Stores payment records.

## Project File Structure

- `app/` - Contains the Flask application.
- `app/__init__.py` - Initialises the Flask application.
- `app/routes.py` - Contains the application routes and functionality.
- `app/templates/` - Contains the HTML/Jinja2 templates for the website pages, including `base.html`, Home, About Us, Login/Register, Search, Add Show and Payment.
- `app/static/` - Contains the CSS stylesheet used to style the web pages.
- `data/` - Contains the CSV files used to populate the database, including users, TV shows and payments.
- `tests/` - Contains automated application tests.
- `tests/conftest.py` - Provides the fixtures used during testing.
- `tests/test_routes.py` - Contains automated tests for the application routes and features.
- `config.py` - Contains the application's configuration settings.
- `tvshow.py` - Imports the Flask application instance from the `app` package to provide an entry point for running the application.
- `tvshow.sql` - Contains the SQL statements used to create or manage the TV Show Database.
- `initialise_db.py` - Initialises the database tables.
- `populate_db.py` - Populates the database using CSV files.
- `requirements.txt` - Lists the required Python packages for the application and tests.
- `Dockerfile` - Defines the Docker image configuration.
- `docker-compose.yml` - Defines the application and database services for Docker Compose.
- `tv_show_database.yml` - Contains the project configuration information.
- `.gitignore` - Excludes files such as environment variables, virtual environment folders and cache files from Git.
- `.env` - Stores local environment variables and database credentials. This file must not be uploaded to GitHub.
- `README.md` - Provides project information and installation instructions.

## Installation and Setup

1. Clone or download the repository.

2. Install Python and PostgreSQL.

3. Open Command Prompt and navigate to the project directory:

   `cd path\to\TvShowDatabase`

4. Create a virtual environment:

   `python -m venv .venv`

5. Activate the virtual environment:

   `.venv\Scripts\activate`

6. Install the required packages:

   `pip install -r requirements.txt`

7. Set the PostgreSQL password as an environment variable in Command Prompt (replace `your_postgresql_password` with your actual PostgreSQL password):

   `set DB_PASSWORD=your_postgresql_password`

8. Initialise the database and create the required tables:

   `python initialise_db.py`

9. Populate the database using the CSV files:

   `python populate_db.py`

10. Start the flask application:

   First, set the Flask application:
   
   'set FLASK_APP=tvshow.py'
   
   Then run Flask:
   
   'python -m flask run'

11. Open the local website address displayed in the terminal.

## Running the Application with Docker

Before running the application using Docker, open Docker Desktop on your computer and wait for the Docker Engine to start.

The application uses PostgreSQL for database connectivity. The database connection details, including the username, password and database name, are stored in a separate .env file. A dedicated database user is configured for the Flask application.

The .env file contains sensitive database credentials and is excluded from GitHub using .gitignore. It must be created and configured locally before running the application with Docker."

Once Docker is running, navigate to the TV Show Database project folder and enter:

   'docker compose up --build'

This builds the Docker image and starts the web application and PostgreSQL database containers using the configuration in docker-compose.yml.

## DevOps Implementation

The project includes the following DevOps practices and supporting technologies:

- **Version Control:** Git and GitHub are used to manage project versions and source code.
- **Automation:** Python scripts initialise the database and populate it with records.
- **Continuous Integration:** A GitHub Actions YAML workflow is used to automate the application testing process.
- **Pipeline:** The `ci.yml` workflow is stored in `.github/workflows/`. It checks out the repository, sets up Python, installs dependencies and runs automated tests using Pytest.
- **Testing:** Pytest is used to run automated tests on the application functionality.
- **Containerisation:** A Dockerfile and Docker Compose configuration are included to define the application and PostgreSQL database environment.
- **Dependency Management:** `requirements.txt` lists the Python packages required to run the application.
- **Configuration Management:** Environment variables are used to manage database connection details and credentials.

## Testing

The application has been tested using Pytest to check its functionality. The automated test suite successfully passed all 17 tests.

The GitHub Actions pipeline is configured to run the automated tests when changes are pushed to the main branch or when a pull request is made to the main branch. It also supports manual execution.

## Project Status

The TV Show Database application and its supporting DevOps files have been developed and tested. The project includes user registration and login, TV show searching, adding TV shows and payment functionality, alongside database automation, version control, continuous integration and testing.

## Developer

Developed for the INFO8021 DevOps Strategy and Automation module at Munster Technological University (MTU).

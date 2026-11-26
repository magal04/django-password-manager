
# VaultSafe - Password Manager

A password management web application built with
Python, Django, and PostgreSQL.

## Features

- User registration and authentication
- Secure password encryption
- Add, edit, view, and delete credentials
- Search saved credentials
- Secure random password generator
- User-specific password storage
- Login attempt protection
- PostgreSQL database integration
- Django admin dashboard

## Technologies

- Python
- Django
- PostgreSQL
- HTML
- CSS
- JavaScript
- Cryptography
- Git and Github

## Installation

1. Clone the repository.
    - git clone https://github.com/magal04/django-password-manager.git
    
2. Create a virtual environment.
    - python -m venv venv

3. Install dependencies:

   - pip install -r requirements.txt

4. Create a local .env file.
    - DJANGO_SECRET_KEY=your_secret_key
    - FERNET_KEY=your_fernet_key
    - DB_NAME=password_manager
    - DB_USER=postgres
    - DB_PASSWORD=your_database_password
    - DB_HOST=localhost
    - DB_PORT=5432

5. Configure your PostgreSQL database.
    - python manage.py migrate

6. Run migrations:
    - python manage.py migrate

7. Start the development server:
    - python manage.py runserver

8. Open http://127.0.0.1:8000/ in your browser.

## Security

    - Website credentials are encrypted before bein stored in the database.
    - Environment variables are used for sensitive configuration.
    - Fernet encryption protects stored website credentials.
    - Django authentication protects user accounts.
    - Password viewing pages use cache protection.
    - Never commit environment variables or encryption keys to GitHub
    
## Author
    - Developed as a full-stack Django portfolio project.
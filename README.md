
# VaultSafe - Password Manager

A password management web application built with
Python, Django, and PostgreSQL.

## Features

- User registration and authentication
- Secure password encryption
- Add, edit, view, and delete credentials
- Search saved credentials
- Random password generator
- User-specific password storage
- Login attempt protection

## Technologies

- Python
- Django
- PostgreSQL
- HTML
- CSS
- JavaScript
- Cryptography

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a local .env file.
5. Configure your PostgreSQL database.
6. Run migrations:

   python manage.py migrate

7. Start the development server:

   python manage.py runserver

## Security

Website credentials are encrypted before being
stored in the database.

Never commit environment variables or encryption
keys to GitHub.

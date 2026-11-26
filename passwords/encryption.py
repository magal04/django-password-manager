import os
from cryptography.fernet import Fernet

KEY = os.getenv("FERNET_KEY")

if not KEY:
    raise ValueError("FERNET_KEY is missing from .env")

cipher = Fernet(KEY.encode())


def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()


def decrypt_password(encrypted_password):
    return cipher.decrypt(
        encrypted_password.encode()
    ).decode()




# from cryptography.fernet import Fernet
# import os

# KEY = os.getenv("FERNET_KEY")

# cipher = Fernet(KEY.encode())


# def encrypt_password(password):
#     return cipher.encrypt(password.encode()).decode()


# def decrypt_password(encrypted_password):
#     return cipher.decrypt(encrypted_password.encode()).decode()




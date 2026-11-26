
import secrets
import string


def generate_password(length=20):

    if length < 12:
        raise ValueError(
            "Password length must be at least 12."
        )

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_+="

    # Guarantee at least one character from each group.
    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(numbers),
        secrets.choice(symbols)
    ]

    all_characters = uppercase + lowercase + numbers + symbols

    # Fill the remaining positions.
    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Randomize character positions.
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)







# import secrets
# import string


# def generate_password(length=16):
#     characters = (
#         string.ascii_letters +
#         string.digits +
#         "!@#$%^&*()-_"
#     )

#     return ''.join(
#         secrets.choice(characters)
#         for _ in range(length)
#     )

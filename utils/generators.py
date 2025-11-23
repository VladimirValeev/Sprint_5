import random
import string


def generate_email(domain="example.com", length=8):
    letters = string.ascii_lowercase + string.digits
    name = "".join(random.choice(letters) for _ in range(length))
    return f"{name}@{domain}"


def generate_password(length=12):
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))

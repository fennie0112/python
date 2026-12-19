class InvalidEmailError(Exception):
    pass


def validate_email(email):

    if "@" not in email:
        raise InvalidEmailError("Email must contain @.")

    if not (email.endswith(".com") or email.endswith(".org")):
        raise InvalidEmailError("Email must end with .com or .org.")

    print("Email is valid.")


try:
    email = input("Enter your email: ")
    validate_email(email)

except InvalidEmailError as e:
    print("Error:", e)
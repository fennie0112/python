class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class Admin(User):
    def __init__(self, username, email, role):
        super().__init__(username, email)   # initialize parent attributes
        self.role = role

a = Admin("admin01", "admin@example.com", "SuperAdmin")

print("Username:", a.username)
print("Email:", a.email)
print("Role:", a.role)
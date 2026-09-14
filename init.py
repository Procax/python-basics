# __init__() is called when an object is created.

class user:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def login(self):
        print(f"{self.name} logged in with email: {self.email}")

user1 = user("Karan", "karan@example.com")

print("User Name:", user1.name)
print("User Email:", user1.email)

# self represents the current object
user1.login()
# Python effectively passes user1 as self.
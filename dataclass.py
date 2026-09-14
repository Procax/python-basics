from dataclass import dataclass

@dataclass
class User:
    id: int
    name: str
    email: str

user1 = User(id=1, name="Alice", email="alice@example.com")
print(user1)  # Output: User(id=1, name="Alice", email="alice@example.com")
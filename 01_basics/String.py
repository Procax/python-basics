def greet(name: str) -> str:
    return f"Hello, {name}!"

greeting = greet("Alice")
print(greeting)  # Output: Hello, Alice!

#List
def calculate_area(number: list[int]) -> int:

    return sum(number)

result = calculate_area([1, 2, 3, 4, 5])
print(result)  # Output: 15

# Dictionary

def get_user() -> dict:
    return {"name": "karan", "age": 30, "city": "New York"}

user_info = get_user()
print(user_info)  # Output: {"name": "karan", "age": 30, "city": "New York"}

def find_user(user_id: int) -> str | None:

    if user_id == 1:
        return "User found: Alice"

    return None
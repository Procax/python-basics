def greet():
    print("Hello, welcome to the program!")

greet()

# Function with parameters
def add(a, b):
    return a + b

result = add(5, 3)
print("The sum is:", result)

# Default parameters

def user(age, name="John"):
    print(f"Name: {name}, Age: {age}")

user(25)
user(30, "Bob")

# Allows a function to accept multiple positional arguments.

def multiply(*nums):
    result = 1

    for a in nums:
        result *= a

        return result
    
print("result:", multiply(2, 3, 4))

# Allows multiple keyword arguments.

def display_info(**details):
    print(details)

display_info(name="Alice", age=30, city="New York")
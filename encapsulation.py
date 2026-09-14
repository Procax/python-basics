class Bankaccount:

    def __init__(self, balance):
        self.__balance = balance  # Private attribute
        # Python doesn't have Java-style private fields, but conventionally _ and name mangling with __ are used.

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance


account = Bankaccount(1000)

account.deposit(500)
print("Current balance:", account.get_balance())  # Accessing the private attribute through a public method
# The 4 pillars of OOP

# You should remember:

# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Interviewers commonly ask:

# Explain all four with a real-world example.
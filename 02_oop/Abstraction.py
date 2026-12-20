from abc import ABC, abstractmethod

class payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass # pass statement is a null operation that does absolutely nothing when executed

class creditcard(payment):
    def pay(self, amount):
        print(f"Paying ${amount} with credit card.")

class upipayment(payment):
    def pay(self, amount):
        print(f"Paying ${amount} with UPI." )

payment1 = creditcard()
payment1.pay(100)  # Output: Paying $100 with credit card.

payment2 = upipayment()
payment2.pay(200)  # Output: Paying $200 with UPI.

payment3 = payment()  # This will raise an error because you cannot instantiate an abstract class

# The 4 pillars of OOP

# You should remember:

# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Interviewers commonly ask:

# Explain all four with a real-world example.
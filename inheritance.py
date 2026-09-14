class animal:

    def eat(self):
        print(" eating.")

class dog(animal):

    def bark(self):
        print("barking.")

# animal1 = animal()
# animal1.eat()

dog1 = dog()
dog1.eat()  # Inherited method from animal class

dog1.bark()  # Method from dog class
# The 4 pillars of OOP

# You should remember:

# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Interviewers commonly ask:

# Explain all four with a real-world example.
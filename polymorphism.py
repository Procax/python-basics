class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Bird:
    def speak(self):
        return "Tweet!"

animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(animal.speak())  # Each animal speaks differently, demonstrating polymorphism

# The 4 pillars of OOP

# You should remember:

# Encapsulation
# Inheritance
# Polymorphism
# Abstraction

# Interviewers commonly ask:

# Explain all four with a real-world example.
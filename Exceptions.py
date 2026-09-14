try:
    number = int("hello")

except ValueError:
    print("Invalid input. Please enter a valid number.")

else:
    print("The number is:", number)

finally:
    print("Execution completed.")

def withdraw(amount, balance):
    if amount > balance:
        raise ValueError("Insufficient funds.")
    else:
        balance -= amount

print(withdraw(100, 50))  # This will raise a ValueError


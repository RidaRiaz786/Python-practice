class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds!")

    def check_balance(self):
        print(f"{self.owner}'s balance: {self.balance}")


# Example usage
account1 = BankAccount("Rida", 1000)   
account1.check_balance()

account1.deposit(500)                  
account1.withdraw(300)                 
account1.withdraw(1500)                
account1.check_balance()
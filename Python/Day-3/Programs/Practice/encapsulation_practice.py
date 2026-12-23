class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
print("Initial Balance:", account.get_balance())
account.deposit(2000)
print("Updated Balance:", account.get_balance())
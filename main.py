#Bank Account

# Base Class
class BankAccount:

    # Constructor
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance      # Private variable (Encapsulation)

    # Deposit amount
    def deposit(self, amount):
        self.__balance += amount
        print("Amount Deposited:", amount)

    # Withdraw amount
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    # Return current balance
    def get_balance(self):
        return self.__balance


# Savings Account inherits BankAccount
class SavingsAccount(BankAccount):

    # Constructor
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    # Calculate interest
    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate / 100
        print("Interest:", interest)


# Current Account inherits BankAccount
class CurrentAccount(BankAccount):

    # Constructor
    def __init__(self, account_number, balance, minimum_balance):
        super().__init__(account_number, balance)
        self.minimum_balance = minimum_balance

    # Check minimum balance before withdrawing
    def withdraw(self, amount):
        if self.get_balance() - amount >= self.minimum_balance:
            super().withdraw(amount)
        else:
            print("Minimum balance should be maintained")


# Create Savings Account object
s = SavingsAccount(101, 10000, 5)

# Deposit money
s.deposit(2000)

# Withdraw money
s.withdraw(3000)

# Display balance
print("Balance:", s.get_balance())

# Calculate interest
s.calculate_interest()

print()

# Create Current Account object
c = CurrentAccount(102, 8000, 2000)

# Withdraw money
c.withdraw(5000)

# Display balance
print("Balance:", c.get_balance())
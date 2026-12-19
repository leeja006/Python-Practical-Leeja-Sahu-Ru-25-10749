"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 3
Question: 3.1 - Multi-Account Banking Application
"""
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number: str, holder: str, initial_balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be 6-12 alphanumeric characters.")
        self._account_number = account_number
        self.holder = holder
        self.__balance = float(initial_balance)
        self.history = [f"OPENED balance={self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isalnum() and 6 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"DEPOSIT +{amount:.2f} -> bal={self.__balance:.2f}")

    def withdraw(self, amount: float, min_balance: float = 500.0):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < min_balance:
            raise ValueError("Overdraft protection triggered.")
        self.__balance -= amount
        self.history.append(f"WITHDRAW -{amount:.2f} -> bal={self.__balance:.2f}")

    def transfer(self, target: "BankAccount", amount: float):
        self.withdraw(amount)
        target.deposit(amount)
        self.history.append(f"TRANSFER -{amount:.2f} to {target._account_number}")

    def get_balance(self) -> float:
        return self.__balance

def main():
    a1 = BankAccount("ACC1001", "Aarav", 5000)
    a2 = BankAccount("ACC1002", "Diya", 2500)
    a1.deposit(1500)
    a1.transfer(a2, 1200)
    BankAccount.update_interest_rate(0.045)
    print(f"Accounts: {BankAccount.total_accounts}, Rate: {BankAccount.interest_rate:.2%}")
    print(f"{a1.holder}: {a1.get_balance():.2f}, {a2.holder}: {a2.get_balance():.2f}")

if __name__ == "__main__":
    main()

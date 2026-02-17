class BankAccount:
    def __init__(self, name: str, acct: str, balance: float):
        self.name  = name
        self.__account_number = acct
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance


    def __service_charge(self):
        self.__balance -= 0.01* self.__balance

    def deposit(self, amount: float):
        if amount > 0:
            self.__balance += amount
            self.__service_charge()
        else:
            raise ValueError("You cannot deposit negative amount")

    def withdraw(self, amount: float):
        if amount > 0:
            self.__balance -= amount
            self.__service_charge()
        else:
            raise ValueError("You cannot withdraw negative amount")

if __name__ == "__main__":
    account = BankAccount("Randy Riches", "12345-6789", 1000)
    account.withdraw(100)
    print(account.balance)
    account.deposit(100)
    print(account.balance)
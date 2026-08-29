class BankAccount:
    def __init__(self, logger, balance=0):
        self.logger = logger
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        self.logger.log(f"deposit: {amount} kr, saldo {self.balance} kr")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.logger.log(f"withdraw: {amount} kr, saldo {self.balance} kr")
            return True

        self.logger.log(f"withdraw: kunde inte ta ut {amount} kr från kontot")
        return False

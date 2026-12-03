from bank_account import BankAccount


class CheckingAccount(BankAccount):
    def __init__(self, ie, baslangy_summa, shot_turi, komissiya):
        super().__init__(ie, baslangy_summa, shot_turi)
        self.komissiya = komissiya

    def withdraw(self, amount):
        return super().withdraw(amount + self.komissiya)

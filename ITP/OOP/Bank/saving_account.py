from bank_account import BankAccount


class SavingAccount(BankAccount):
    def __init__(self, ie, balans, shot_turi, payyz):
        super().__init__(ie, balans, shot_turi)
        self.payyz = payyz

    def payyz_qosu(self):
        self.balans *= (self.payyz / 100 + 1)
        print("Пайыз косылгандагы сумма", round(self.balans, 1))

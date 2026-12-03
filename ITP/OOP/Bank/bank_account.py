class BankAccount:
    bank_aty = "Казкоммерц Банк"
    jalpy_shot_sany = 0
    minimum_balans = 500

    def __init__(self, ie, baslangy_summa, shot_turi):
        self.ie = ie
        if baslangy_summa < 0:
            raise ValueError("Бастапқы сумма 0 ден төмен")
        self.balans = baslangy_summa
        self.shot = shot_turi
        BankAccount.jalpy_shot_sany += 1
        self.shot_nomiri = BankAccount.jalpy_shot_sany
        self.tarih = []

    def deposit(self, summa):
        # ------------ raise ---------------
        if summa <= 0:
            raise ValueError("Сумма 0 ден үлкен болу керек")

        self.balans += summa
        print(f"{summa} тенге салынды. Жана баланыс: {self.balans}")

    def withdraw(self, amount):
        if amount > self.balans - self.minimum_balans:
            print("Қате: балансыңызда жеткілікті қаражат жоқ")
            return False
        else:
            self.balans -= amount
            print(f"{amount} тенге алынды. Жана баланс: {self.balans}")
            return True

    def transfer(self, basga_shot, summa):
        if self.withdraw(summa):
            basga_shot.balans += summa
            print(f"{summa} теңге {basga_shot.ie}-ге аударылды")
        else:
            print("Аудару сәтсіз аяқталды")

    def payyz_qosu(self):
        print("Бұл шотта пайыз жоқ")

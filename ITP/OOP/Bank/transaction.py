class Transaction:
    def __init__(self, turi, summa):
        self.turi = turi
        self.summa = summa

    def __str__(self):
        return f"{self.turi}: {self.summa} тенге "

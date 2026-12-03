from transaction import Transaction
from bank_account import BankAccount
from saving_account import SavingAccount
from checking_account import CheckingAccount


a = BankAccount("A", 2000, "жинақ")
b = SavingAccount("B", 2000, "жинақ", 10)
c = CheckingAccount("C", 2000, "ағымдағы", 50)

for s in (a, b, c):
    s.withdraw(100)

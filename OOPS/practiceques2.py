class Account:
    def __init__(self, balance, account):
        self.balance = balance
        self.account = account
    
    def debit(self, amount):
        self.balance =- amount
        print("Rs.", amount, "was debited")
        print("total balance =", self.get_balance())
    def credit(self, amount):
        self.balance =+ amount
        print("Rs.", amount, "was created")
        print("total balance =", self.get_balance())
    def get_balance(self):
        return self.balance
acc1 = Account(10000, 14060110047707)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(100000)
acc1.debit(15000)
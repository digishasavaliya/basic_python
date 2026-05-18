class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc

    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,  " was debited")
        print("total balance:",self.get_bal())

    def cedit(self,bal):
        self.balance+=bal
        print("Rs.",bal,  " was cedited")
        print("total balance:",self.get_bal())

    def get_bal(self):
        return self.balance


a1= Account(10000,101)


# print(a1.balance)
# print(a1.account_no)

a1.debit(1000)
a1.cedit(500)
class bank:
    def __init__(self,balance):
        self.balance=balance
obj1=bank(50000)
print(obj1.balance)




##protection account
class bank:
    def __init__(self,balance):
        self.__balance=balance
        
    def display_balance(self):
        print("the balance is :",self.__balance)
obj1=bank(50000)
obj1.display_balance()



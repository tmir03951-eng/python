class bank_account:
    def __init__(self,name,balance,tpin):
        self.name=name
        self.__balance=balance
        self.__tpin=tpin
        self.__entered_tpin=input("enter your pin :> ")
    def deposit(self,ammount):
        if self.__tpin==self.__entered_tpin:
            if ammount>0:
                self.__balance+=ammount
                print("ammount deposit sucessfully>>>")
            else:
                print("invalid deposit ammount >>>")
        else:
            print("incorrect tpin try again.....")
            
    def withdraw(self,ammount):
            if self.__tpin==self.__entered_tpin:
              if ammount >0 and ammount <= self.__balance:
                  self.__balance-=ammount
                  print("withdraw sucessfully")
              else:
                  print("invalid balance")
            else:
                print("incorrect tpin try again....")
                
    def checkbalance(self):
        print("current balance is :",self.__balance ) 
        
        
account1=bank_account("ayan",50000,"5544")  
account1.deposit(100)
account1.checkbalance()
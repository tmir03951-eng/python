from abc import ABC ,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
class googlepay(payment):
    def pay(self,amount):
        print(f'the ammount in google pay : {amount} paid sucessfully')
        
    def refund(self,amount):
        print(f'the ammount in google pay : {amount} refund sucessfully')
        
        
class phonepe(payment):
    def pay(self,amount):
        print(f'the ammount in google pay : {amount} paid sucessfully')
        
    def refund(self,amount):
        print(f'the ammount in google pay : {amount} refund sucessfully')
        
        
p1=googlepay()
p1.pay(3000)

p2=phonepe()
p2.refund(200)
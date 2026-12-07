from abc import ABC ,abstractmethod
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass



class SBI_ATM(ATM):
    def withdraw(self):
        print("cash withdraw sucessfully....")
obj1=SBI_ATM()
obj1.withdraw()
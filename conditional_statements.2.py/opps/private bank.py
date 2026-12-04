
class mybank:
    def __init__(self,name,adress,acc_num,cellnumber,pin):
        self._name=name
        self._adress=adress
        self._acc_num=acc_num
        self.__cellnumber=cellnumber
        self.__pin=pin
        
        
    def display_private_detail(self):
        print(f"your cell number is : {self.__cellnumber},your pin is : {self.__pin}")
        
athar=mybank("tawseef","warpora kupwara",1234546,8493954609,778)
print(athar._name,athar._adress,athar._acc_num)
athar.display_private_detail()
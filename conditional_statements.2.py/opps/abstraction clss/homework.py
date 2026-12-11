class Three:
    def C_M(self,*args):
        return sum(args)
    
class Five:
    def C_M(self,*args):
        return sum(args)

class Six:
    def C_M(self,*args):
        return sum(args)
obj1=Three()
obj2=Five()
obj3=Six()
print(obj1.C_M(80,66,78))
print(obj2.C_M(88,55,46,78,88))
print(obj3.C_M(89,88,77,98,88,77))





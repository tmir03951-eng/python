class Dog:
    def sound(self):
        print("bark...")
    
    
class Cat:    
    def sound(self):
        print("meo...")
        
class Crow:
    def sound(self):
        print("crew crew...")
        
def acess(a):
    a.sound()
            
dog=Dog()
cat=Cat()
crow=Crow()

acess(dog)
acess(cat)

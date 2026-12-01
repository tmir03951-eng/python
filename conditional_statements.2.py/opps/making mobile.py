class Mobile:
    def __init__(self,Colour,ram,storage,processor):
        self.colour=Colour
        self.ram=ram
        self.stroage=storage
        self.processor=processor
        
    def displayColour(self):
            print(f"the Colour of the mobile is {self.colour}")
    def displayram(self):
            print(f"the ram is {self.ram}")
    def displaystorage(self):
        print(f"the stroage is {self.stroage}")
    def displayprocessor(self):
        print(f"the processor is {self.processor}")
        
samsung_s24=Mobile("red","32GB","512GB","")
samsung_s24.displayColour()

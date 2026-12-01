class RR:
    def __init__(self,Colour,Interior):
        self.colour=Colour
        self.interior=Interior
        
    def displayColour(self):
            print(f"the Colour of the car is{self.colour}")
    def displayInterior(self):
            print(f"the Interior is{self.interior}")
            
rr_phantom=RR("dim red","star constellation")
rr_ghost=RR("blue","led lights")
rr_phantom.displayColour()
rr_phantom.displayInterior()
rr_ghost.displayColour()
rr_ghost.displayInterior()



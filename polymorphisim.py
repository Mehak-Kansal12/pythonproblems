#method overriding = function overriding
#modify the parent properties
class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound(self):
        print("Dog is barking")
class Cat(Animal):
    def sound(self):
        print("Cat meow meow")
for pet in [Dog(),Cat()] :
    pet.sound() 
#parent class : calculate delivery charges
class DeliveryAgent():
    def calculate_Deliver_charge(self,distance):
        return 0
class CycleDeliver(DeliveryAgent):
    def calculate_Deliver_charge(self,distance):
        return 10*distance
class BikeDeliver(DeliveryAgent):
    def calculate_Deliver_charge(self,distance):
        return 50*distance
class privateJet(DeliveryAgent):
    def calculate_Deliver_charge(self,distance):
        return 50000*distance 
def get_delivery_agent(mode):
    if mode=="cycle":
        return CycleDeliver()
    elif mode=="bike":
        return BikeDeliver()
    elif mode=="privatejet":
        return privateJet()
    else:
        print("Invalid mode! Defaulting to cycle")
        return CycleDeliver()
distance=int(input("Enter distance in km only"))
mode=input("Enter Mode (cycle/bike/privatejet)").lower()
agent=get_delivery_agent(mode)
charge=agent.calculate_Delivery_charge(distance) 
print(f"Total charges are= Rs {charge}")              
                                 
                                 
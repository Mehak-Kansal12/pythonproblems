#hiding internal implementation and showing only those things which are useful to user
#by abstraction class:abstraction achieved by 0% to 100% . abstract method can be present can be not in class
#by interface abstraction :abstarction achieved 100%
#abstract function doest not have body means we cant implement it means jisko hide krna hai usko abstract function bnadenge
#iski implementation hm child class mai krba skte hai abstract function ki
from abc import ABC , abstractmethod
class Animal(ABC):
    @abstractmethod #isme joh tha woh sara hgide krdiya toh abstraction achieved by 100%
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        return "Bark"
class Cat(Animal):
    def sound(self):
        return "Meow"
d=Dog()


c=Cat()
print(d.sound())
print(c.sound())  
from abc import ABC , abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self,amount):
        pass
class UPI(Payment):
    def make_payment(self, amount):
        print(f"Paid Rs{amount} using UPI")
class Card(Payment):
    def make_payment(self, amount):
        print(f"Paid Rs {amount} using Card")
u=UPI()
c=Card()
u.make_payment(1000)
c.make_payment(50000)                     
         
    
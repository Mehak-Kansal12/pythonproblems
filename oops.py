class Animal:
    def eat(self):
        print("Animal Eats")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
d=Dog()
d.eat()  #We create only one object only for dog class and we can call parent class from that only
d.bark() 
#Single Inheritance : Parent ka ek hii child
#Multilevel Inheritance:
class A:
    def featureA(self):
        print("This is feature of A")
class B(A):  #this represents that B is child of A        
    def featureB(self):
        print("This is feature of B")
class C(B):
    def featureC(self):
        print("This is feature of C")
obj=C()
obj.featureA()                                       
obj.featureB()  
obj.featureC()
#Multiple Inheritance: parents muiltiple but child single
class A:
    def featureA(self):
        print("This is feature of A")
class B:  #this represents that B is child of A        
    def featureB(self):
        print("This is feature of B")
class C(A,B):
    pass
obj=C()
obj.featureA()
obj.featureB()
#hybrid : combination of multiclass and multiple
#example of inheritance
class Account:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def details(self):
        print("Name:",self.name)
        print("Balance:",self.balance)
class savingAccount(Account):
    def __init__(self, name, balance,interest):
        super().__init__(name,balance)
        self.interest=interest
    def showInterest(self):
        print("Interest rate:",self.interest," % ")
sa=savingAccount("Narain",2000000000000,7)
sa.details()
sa.showInterest()                        
        
        
  
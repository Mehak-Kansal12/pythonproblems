#what is encapsulation:binding of data into single entity (class) so that data beecome restricted means another class cant use that data directly(means used to hide data) 
# Binding data+methods into a single unit and restricting direct access to some data to protect it
#Access modifiers:Default,public,protected,private
class Student:
    def __init__(self,marks,name):
        self.name=name
        self.marks=marks  #everything public here
s=Student(20,"Neeraj")
print(s.name)
print(s.marks) 
#ProtectedMember(_variable):parent and child ka relationship is mendatory
class Employee:
    def __init__(self,name,salary):
        self._salary=salary
        self.name=name
class Developer(Employee): #here class and parent are linked 
    def show(self):
        print("Salary:",self._salary)
d=Developer("Mehak",70000000)
d.show()
print(d._salary)                        

class bank_Account:
    def __init__(self,balance):
        self.__balance=balance
    def getBalance(self):
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            print("Tu gareeb :")
a=bank_Account(50000000)
a.deposit(0)
print(a.getBalance())
# s nme age address add=privater
class Details:
    def __init__(self,address,name,age):
        self.__address=address
        self.name=name
        self.age=age
    def getaddress(self):
        return self.__address
    #def access(self,addresss):
    #    print("USA")
d=Details("USA","Mehak",19)
print(d.getaddress())
print(d.name,d.age,d.getaddress())   
     
                            
                
#Q5. Train Ticket Fare Calculator
#Create class Ticket storing:
#passenger name
#distance (in km)
#Task:
#Fare Rules:
#First 5 km → ₹20/km
#After 5 km → ₹15/km
#Write a method that calculates total fare based on distance
class Ticket:
    def __init__(self,name,dis):
        self.name=name
        self.dis=dis
    def fare(self):
        if self.dis<=5:
            return self.dis*20
        firstfive=5*20
        afterfive=(self.dis-5)*15
        return firstfive+afterfive
name=input("Enter the name of the passenger:") 
dist=float(input("Enter the distance and please take in KMs on ly:"))
tic=Ticket(name,dist) 
fare=tic.fare()
print("\n The details are given below:") 
print("The passenger name is",tic.name) 
print("The distance is",tic.dis,"km")
print("The total fare is",fare)
            
        

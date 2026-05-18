#Q2. Student Result Calculator
#Create a class Student with:
#name
#marks in 3 subjects (given via constructor)
#Task:
#Write a method to calculate total marks, percentage, and return Pass/Fail
#(Pass → percentage ≥ 40)
class Calculator:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def cal(self):
        val=0
        for i in self.marks:
            val+=i
        a=(val/len(self.marks)*100)*100
        if a>=40:
            return"Pass"
        else:
            return"Fail"   
z=Calculator("mhk",[90,90,100])
print(z.name,z.cal())         
        

             



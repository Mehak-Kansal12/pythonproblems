#Write a Python program that simulates a simple lottery system:
#Generate 5 random numbers between 1 and 50.
#Store them in a list.
#Display the winning numbers.
num= [5, 12, 27, 38, 44]
import random
list1=[]
for i in range(1,6):
    A=random.randint(1,50)
    list1+=[A]
print(list1)
count=0
for i in num:
    for j in list1:
        if i==j:
            count+=1
            print("Matched",count)
    
   
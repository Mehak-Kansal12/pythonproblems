#1. Write a Python program to take an integer, float, and string input from the user and print them using f-string:
a=int(input("Enter a number :"))
b=float(input("Enter a number : "))
c=str(input("Enter a value : "))
print(f"{a} {b} {c}")

#2. Write a program to check the type of variables: integer, float, string, list, tuple, dictionary:
num1=int(input("Enter a number :"))
num2=float(input("Enter a number"))
num3=str(input('Enter a value:'))
countries=['USA','Australia','London']
chocolates=('dark','silk')
print(type(num1))
print(type(num2))
print(type(num3))
print(type(countries))
print(type(chocolates))

#3. Write a program that takes two numbers as input and prints their sum, difference, product, and division:
a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
c=a+b
print("the sum is:",c)
c=a-b
print("the diff is:",c)
c=a*b
print("the multiplication is:",c)
c=a%b
print("the remainder is:",c)
c=a/b
print("the division is:",c)

#4. Write a program that converts Celsius to Fahrenheit:
Temperature=int(input('Enter Temperature'))
Fahrenheit=((9*Temperature)/5 + 32)
print(f"{Temperature} degree equals to {Fahrenheit} degree Fahrenheit")

#5. Write a program that takes your name and age as input and prints: 'My name is X and I am Y years old.
name=input("Enter a value")
age=int(input("Enter a value")) 
print(f"My name is {name} and I'm {age} years old")

#6. Write a program to swap two variables using input from the user:
a=int(input("Enter first number"))
b=int(input("Enter second number"))
print("Before swapping a=",a,"b=",b)
a=a+b
b=a-b
a=a-b
print("After swapping a=",a,"b=",b) 

#7. To check variable is mutable or immutable:
value=eval(input())
a=type(value)
if a in (list,set,dict):
    print("mutable")
else:
    print("immutable")
    
#8. Write a program to perform all arithmetic operations on two numbers:
#ARITHEMATIC OP:
a=int(input())
b=int(input())
c=a+b
print("the sum is:",c)
c=a-b
print("the diff is:",c)
c=a*b
print("the multiplication is:",c)
c=a%b
print("the remainder is:",c)
c=a/b
print("the division is:",c)

#9.Write a program to check whether two numbers are equal using comparison operators:
num1=int(input("Enter 1st number:"))
num2=int(input("Enter a second number :"))
if num1==num2:
    print(f"both numbers are equal to {num1}")
else:
    print(f"{num1} and {num2} are not equal")
        
#10. Write a program to demonstrate bitwise operators (&, |, ^, <<, >>) on two numbers.
#bitwise operator:
a=int(input("Enter 1st number"))
b=int(input("Enter 2nd number"))
print("a & b :",a & b)
print("a|b" , a|b)
print("a^b:", a^b)
print("a<<b",a<<b)
print("a>>b:",a>>b)

#11. Write a program to check whether a number lies between 10 and 50 using logical operators  :
a=int(input("Enter a number"))
b=10
c=50
if a>b and a<c:
    print(a , 'Lies between', b ,"and", c)
else:
    print(a ,"not lies between",b ,"and" , c )   
          
#12. Write a program to check membership of an element in a list using 'in' and 'not in':
fruits = ["Apple", "Mango", "Litchi", "Plum"]
a = input('Enter an element: ')

if a in fruits:
    print(a, "lie in fruits")
elif a not in fruits:
    print(a, "does not lie in fruits")

#13. Write a program to check whether a number is positive, negative, or zero:
num=int(input("Enter a number:"))
if num>0:
    print(f"{num} is positive") 
elif num<0:
    print(f"{num} is negative")
else:
    print(f"{num} num is zero")                 

#15.Write a program to check whether a number is even or odd using if-else:
a=int(input("Enter a number :"))
b=2
if a%b==0 :
   print( a , "is even")
else :
   print(a ,"is odd")
   
#16. Write a program to find the largest of three numbers using nested if-else:
a=int(input("Enter first num:"))   
b=int(input("Enter second num:"))   
c=int(input("Enter third num:"))   
if a>b:
    if a>c:
        print(f"{a} is greatest")
    else:
        print(f"{c} is greatest")
else:
    if b>c:
        print(f"{b} is greatest")
    else:
        print(f"{c} is greatest")     
        
                      
# 17. Write a program to print all numbers from 1 to 20 using a for loop:
for i in range(1,21):
    print(f"numbers from 1 to 20 are {i}")    
    
#18.Write a program to print the multiplication table of a given number using a while loop :
number=int(input("Enter a number"))
i=1
while i<=10:
    print(number," * i = ",number*i)
    i+=1   
    
#19.Write a program to search an element in a list using for-else:
li=[12,43,89,78,67]
x=int(input())
for num in li:
    if num==x:
        print(x," is present in ", li )
else:
    print(x," is not present in ", li)    
    
# 20. Write a program to check whether a number is prime using a while-else:
num=int(input("Enter  a number : "))
while num in i (2,int(num**0.5)+1):
        if  num%i==0:
            print(num,"is not prime number")
            break
        a+=1
else:
    print(num," is not prime number ")  
          
#21. Write a program that prints numbers from 1 to 10 but skips 5 using continue:
for i in range(1,11):
    if i==5:
        continue
    print(i)
    
#22. Write a program that prints numbers from 1 to 10 but stops when it reaches 7 using break:
for i in range(1,11):
    if i==7:
        break
    print(i)    
    
#23. Write a program that prints 'Hello' five times but does nothing when the loop counter is 3 (usepass):
str1="Hello"
for i in range(1,7):
    if i==3:
        pass
print(str1*i)     
    
# 25. Write a program to generate squares of numbers using a for loop with an iterator:
num=int(input("Enter a number :"))
for squares in range(1,num+1):
    count=squares*squares
    print(count)             

   
 
    
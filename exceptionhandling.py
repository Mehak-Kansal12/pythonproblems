#try:
#a=10
#b=20
#print(a+b)
#print("This is before Exception")
#c=a/0
#except:
#print("This is after exception")
#the above code will not run beccoz of indentation error
#try:
#    a=10/0  #jha exception aarha hai yah ane ke chances hai
#except:
#    print("Hi my name is Mehak")    
#try:
 #   num=int(input("Enter a number:"))
  #  result=10/num
#except ZeroDivisionError:
 #   print("You cannot divide by zero")
#except ValueError:
 #   print("Invalid input,please enter a new number") 
#try:
 #   x=int(input("Enter a number:"))
  #   print("result :",10/x)
#except:
#    print("Cannot divide by zero")
#else:
 #   print("Division isuccesfull")
#Write a program that takes two numbers and handles division by zero.
#try:
#    a=int(input("Enter first number:"))
#    b=int(input("Enter second number:"))
#    Res=a/b
#except ZeroDivisionError:
#    print("You cannot divide by zero")
#takeuser input and convert it to integer, handle if user enters invalid input # divides by zero.
#try:
#    a=int(input("Enter first number:"))
#    b=int(input("Enter second number:"))
#    Res=10/a
#except ZeroDivisionError:
#     print("You cannot divide by zero")
#except ValueError:
#    print("Invalid input,please enter a new number") 
#Raise an exception if a user enters a negative number. #it is custom exception :in which u create an exception by ur own
try:
    number=int(input("Enter a number: "))
    if number<0:
        raise ValueError("Negative number occured")
    print("The number is", number)
except ValueError as num:
    print("the error is ",num)        
#raises an exception if marks entered are not between 0 and 100.    
try:
    a=int(input())
    b=100
    c=0
    if a>b or c>a:
        raise ValueError("Number not lies between 0 and 100")
    print("the number is",a)
except ValueError as num1:
    print("the error is",num1)    
   

        
# Write a program to find the largest of three numbers using nested if-else
a=int(input("Enter a number"))
b=int(input("Enter a second number"))
c=int(input("Enter a third number"))
if a>b :
    if a>c:
        print(a, "is greatest")
    else:
        print(c, "is greatest")    
else:
    if b>c:
        print(b, "is greatest")
    else:
        print(c, "is greatest")        
        
# Write a Python program using nested if-else to find the largest of three numbers.
#Your program should also correctly handle the case when two numbers are equal and they are the largest.   
a=int(input("Enter a number"))
b=int(input("Enter a second number"))
c=int(input("Enter a third number"))
if a>b:
    if a==c:
        print(f"both {a} and {c} are equal and greatest")
    else:
        print(f"{a} is greatest")
else:
    print(f"{b} is greatest")        
if b>c:
    if b==a:
        print(f"both {b} and {a} are greatest")
    else:  
        print(f"{c} is greatest") 
else:
      print(f"{c} is greatest")                
if c>a:
    if c==b:
        print(f"both {b} and {c} are greatest")
    else:
        print(f"{a} is greatest")  
else:
    print(f"{b} is greatest") 
             
        
        
                    
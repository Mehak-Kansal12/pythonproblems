a = int(input("Enter a number:" ))
b = int(input("Enter a second number: "))
c = int(input("Enter a third number: "))

if a == b == c:
    print("All three numbers are equal")
elif a >= b and a >= c:
    if (a == b) or (a == c):
        print(f"Both {a} and another number are greatest")
    else:
        print(f"{a} is greatest")
elif b >= a and b >= c:
    if b == c:
        print(f"Both {b} and {c} are greatest")
    else:
        print(f"{b} is greatest")
else:
    print(f"{c} is greatest")
    
#20. Write a Python program to find the GCD of two numbers:
num1=int(input())
num2=int(input())
l1=[]
for i in range(1,num1+1):
    if num1%i==0:
        l1.append(i)
    else:
        pass  
for j in range(1,num2+1):
    if num2%i==0:
        l1.append(i)
    else:
        pass   
print         


lista=["A", "k" ,"k","A"]
if lista[1:5]==lista[::-1]:
    print(f"{lista} is palindrome")
else:
    print("not")         
#SWAP TWO NUMBERS WITHOUT USING THIRD VARIABLE
a=10
b=20
print("Before swapping a=",a,"b=",b)
a*=2
b/=2
print("After swapping a=",a,"b=",b)

a=5
b=10
print("Before swapping a=",a,"b=",b)
 
a=a+b
b=a-b
a=a-b
print("After swapping a=",a,"b=",b) 

          
number=int(input("Enter a number"))
i=1
while i<=10:
    print(number,"*i = ",number*i)
    i+=1
#sum of n natural numbers 
n=int(input())
sum=0
for i in range (1,11):
      sum+=i
print(sum)      

li=[12,43,89,78,67]
x=int(input())
for a in li:
    if a==x:
        print(x," is present in ", li )
        break
else:
    print(x, "is not present in ", li) 
    
num=int(input("Enter a number : "))
a=2
while a<num:
        if  num%a==0:
            print(num,"is not prime number")
            break
        a+=1
else:
    print(num," is prime number ")       
    
num=int(input("Enter a number :"))
for squares in range(1,num+1):
    count=squares*squares
    print(count)  
    
 
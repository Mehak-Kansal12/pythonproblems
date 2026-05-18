n=int(input())
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end="")
        num+=1
    print() 
n=int(input())
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end="")
    print()  
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="") 
    for j in range(i-1,0,-1):
        print(j,end="")
    print()  
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()     
for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    print()                             
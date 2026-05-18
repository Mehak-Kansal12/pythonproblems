"""rows=5
for i in range (1,rows+1):
    for j in range (i):
        print("*",end=" ")
    print()
#output        
#*
#* *
#* * *
#* * * *
#* * * * *  
for i in range(rows):
    for j in range (i+1):
        print("*",end=" ")
    print() """          
    

n=int(input())
"""for i in range(0,n):
    for j in range(i+1):
        print("*",end=" ")
    print()        """
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print() 
n=int(input())    
for i in range(n):
    print(" "*(n-i-1),end="")
    for j in range(2*i+1):
        print("+",end="")
    print()           
            
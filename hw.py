print("day 5")
print("Todays Topic is Nested looping")

for i in range(1,4):
    for j in range(1,4):
        print(i*j,end=" ")
    print()    
    
rows=5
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
    
rows=5
for i in range(1,rows+1):
    for j in range(i):
        print("1",end=" ")
    print()        
    
#output    
#1
#1 1
#1 1 1
#1 1 1 1
#1 1 1 1 1

rows=5
for i in range(1,rows+1):
    for j in range(i):
        print(i,end=" ")
    print()    
#output:
#1
#2 2
#3 3 3
#4 4 4 4
#5 5 5 5 5

rows=5
num=1
for i in range(1,rows+1):
    for j in range(i):
        print(num,end=" ")
        num+=1
    print() 

#output     
#1
#2 3
#4 5 6
#7 8 9 10
#11 12 13 14 15
    
rows=10
for i in range(rows):
    for j in range(rows-i-1):
        print(" ",end=" ")
    for j in range ((i+1)):
        print(" ",end="*")
    print()     
    
rows=7
for i in range(rows,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()    
    
rows=10
for i in range(1,rows,+1):
    for j in range(i):
        print(" ",end=" ")
    for j in range(i+1):
        print(" ",end="*")    
    print()         
    
    

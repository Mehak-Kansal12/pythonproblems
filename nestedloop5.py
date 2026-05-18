rows=5
for i in range(rows+1,1,-1):
    for j in range(i):
        print("*",end=" ")
    print() 
    
#output 
#* * * * * *
#* * * * *
#* * * *
#* * * 
#* *
for i in range(rows):
    for j in range(rows-i,0,-1):
        print("*",end=" ")
    print()  
      
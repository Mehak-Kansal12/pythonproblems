rows=5
for i in range(rows):
    for j in range(rows-i-1):
        print(" ",end=" ")
    for j in range(1*i+1):
        print(" ",end="*")      
    print()       
    
#output            
#        *
#       * *
#     * * *
#   * * * *
# * * * * *    
    
for i in range(rows):
    for j in range(rows-i):
        print(" ",end="")
    print("*"*i)
  
 
            
          
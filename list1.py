#syntax:
         # Expression for item in iterable if condition
         
squares=[x**2 for x in range(1,11)]
print(squares)   
      
even=[ x for x in range(1,11) if x%2==0]
print(even)

#print matrix:
matrix=[
    [1,2,3],  #row idx=0
    [4,5,6],   #idx1
    [7,8,9]     #idx2
]
print(matrix[1][2])  #matrix[rowindex][columnindx][1=2nd row][2=3rd colm of2nd row]
print(matrix)
for row in matrix:
    for val in row:
        print(val,end=" ")
    print()    
        
#Add digits of a number:        
num= int(input('Enter a number :'))
total =0

while num>0:
    digit=num%10
    total+=digit
    num//=10
print("Sum of digits : ", total)  

#sum of elements in a each row:
matrix=[
    [2,3],
    [4,5]
]  
count=0
for row in matrix:                       #for val in row:
                                        #print(val, end=" ")
    count+=sum(row)
    print("Sum = " ,count)
    count=0  
    print()
list1=[45,90]
print(sum(list1))      

matrix = [
    [2, 3],
    [4, 5]
]

for row in matrix:
    # Print all values in the row
    for val in row:
        print(val, end=" ")
    
    # Calculate sum of the row AFTER inner loop
    count = sum(row)
    print("Sum =", count)  # print sum
    print()  # newline for next row
    
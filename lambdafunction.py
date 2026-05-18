#It is in built function it has no name
#A lambda function is small,anonymous(nameless) function in python
#it can take any number of args but can have only one expression
#Lambda args:expression
sq=lambda x:x*x
print(sq(5))
#WALambda fuction which gives greatest no 
maximun=lambda a,b:a if a>b else b #print a if a>b else print krega b
print(maximun(100,20))
nums=[1,2,3,4,5]
sq=list(map(lambda x:x*x,nums))
print(sq)
#ragged list(Jagged list):Size can be same or not
#eg : matrix 3cross 3 means 9 elemnts but we insert only 5 elemnts 
jag=[
    [1,3,2],
    [4,5],
    [6]
]
for row in jag:
    print("Sum of each row:", sum(row))
#2d list
matrix=[
    [1,2,3],
    [2,3,4],
    [8,9,8]
]    
print(matrix[1][2])
for row in matrix:
    for val in matrix:
        print(val,end=" ")
    print()  
#directory is a folder in which we can store file ,file occupies storage         

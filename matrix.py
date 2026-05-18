#Q1: Read two integers R and C (rows, columns). Then read R lines, each containing exactly C space-separated integers, to form a 2D matrix. If any input row does not contain exactly C integers, print Invalid matrix and stop. Otherwise, print the matrix (row-wise, one row per line) and on the last line print Sum=<total> where <total> is the sum of all elements.
#Input:
#2 3
#1 2 3
#4 5 6
#Output:
#1 2 3
#4 5 6
#Sum=21
R=int(input())
C=int(input())
count=0
mat=[]
for _ in range(R):
    l1=list(map(int,input().split()))
    mat.append(l1)
    if len(l1)!=C:
        print("Invalid matrix")
        break
    for i in l1:
        count+=i
else:
   
    for row in mat:
        print(*row )
    print("Sum=",count)    
#Read dimensions R C, then two matrices A and B of size R×C. Validate both matrices strictly. If valid, print their sum matrix A+B (row-wise). If any row length mismatches or element is non-integer, print Invalid input. If dimensions mismatch between A and B, print Invalid dimensions.
R,C=map(int,input().split())
matA=[]
matB=[]
for _ in range(R):
    try:
        row1=list(map(int,input().strip()))
        row2=list(map(int,input().strip()))
        matA.append(row1)
        matB.append(row2)
    except ValueError :
        print("Invalid Input")
        exit()
    if len(row1)!=len(row2):
        print("Invalid Input")
        exit()
        break
else:
    mat=[]
    for row in matA:
        for col in matB:
            for i in row:
                for j in col:
                    mat.append(i+j)
    print(mat)                
                    
                    
        
            
       
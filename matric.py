#Q1: Read two integers R and C (rows, columns). Then read R lines, each containing exactly C space-separated integers, to form a 2D matrix. If any input row does not contain exactly C integers, print Invalid matrix and stop. Otherwise, print the matrix (row-wise, one row per line) and on the last line print Sum=<total> where <total> is the sum of all elements.
#Input:
#2 3
#1 2 3
#4 5 6
#Output:
#1 2 3
#4 5 6
#Sum=21
R,C=map(int,input().split())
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
for row in mat:
    print(*row)
print("sum",count)
    
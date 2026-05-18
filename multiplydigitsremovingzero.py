#given a non-negative integer N, compute the product of its non-zero digits using functools.reduce. If all digits are zero (e.g., 0), the product should be 0. No loops.
from functools import reduce
s=input().strip()
if not s.isdigit():
    print("Invalid Input")
else:
    N=list(map(int,s))
    nonzero=list(filter(lambda d:d!=0,N))
    if len(s)>0 and all(d==0 for  d in N):
        print(0)
    else:
        product=reduce(lambda a,b:a*b , nonzero)
        print(product)  
#Q4Given a list of raw names (may include extra spaces and mixed case), perform:
#Strip spaces and title-case each name using map.
#Filter out names shorter than 3 characters after cleaning.
#Output the cleaned list. Use only map and filter (no loops/comprehensions).

#Input: aLiCe BOB _jo Ann_Marie 
#Output: ['Alice', 'Bob', 'Ann Marie']    
l1=input().split()
l2=map(lambda d:d.replace("_"," "),l1)
cleaned=list(map(lambda d: d.strip().title(),l2))
filtered=list(filter(lambda d:len(d)>=3,cleaned))
print(filtered)
      
        
    
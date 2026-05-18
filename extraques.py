def show_largest(a,b,c):
    print(max(a,b,c))
a,b,c=map(int,input().split())
show_largest(a,b,c)    

def largest(a,b,c):
    return max(a,b,c)
a,b,c=map(int,input().split())
print(largest(a,b,c))

def show_second_largest(a,b,c):
    x,y,z=sorted([a,b,c])
    print(y)
a,b,c=map(int,input().split())
show_second_largest(a,b,c)
def show_second_largest(a,b,c):
    return sorted([a,b,c])[1]
a,b,c=map(int,input().split())
print(show_second_largest(a,b,c))

def show_largest_and_second(a,b,c) :
    x,y,z=sorted([a,b,c])  #x<=y<=z
a,b,c=map(int,input().split())
show_largest_and_second(a,b,c)    
def largest_and_second(a,b,c):
    x,y,z=sorted([a,b,c]) 
    return z,y
a,b,c=map(int,input().split())
a,b=largest_and_second(a,b,c)
print(a,b)  
#Display sum and avg (2 decimals) of numbers in range i to j (inclusive):
def show_sum_avg(i,j):
    if i>j:
        i,j=j,i
    n=j-i+1
    total=(i+j)*n//2 #arithmetic series sum(integers)
    avg=total/n
    print(total,f'{avg:2f}')
i,j=map(int,input().split())
show_sum_avg(i,j)
#return
total=(i+j)*n//2 #arithmetic series sum(integers)
avg=total/n 
print(total,f"{avg: .2f}")
i,j=map(int,input().split())
show_sum_avg(i,j)
def sum_and_avg(i,j):
     if i>j:
         i,j=j,i
    n= j-i+1
    total=(i+j)*n//2 #arithmetic series sum(integers)
    avg=total/n
    return total,round(avg,2)
i,j=map(int,input().split())
s,a=sum_and_avg(i,j)
print(s,f"{a: .2f}")

def show_reverse(n):
    rev=0
    while n>0:
        rev=rev*10 + n%10
        n//=10
    print(rev)
n=int(input()) 
show_reverse(n)
def reverse_number(n):
    rev=0
    while n>0:
        rev=rev*10 + n%10
        n//=10
    return rev
n=int(input())
print(reverse_number(n))  

#pallindrome 
def show_pallindrome(n):
    rev=int(str(n)[::-1])
    if rev==n:
        print("Pallindrome")
    else:
        print("Not pallindrome")
n=int(input())
show_palindrome(n)

def is_palindrome  (n):
    return str(n) == str(n)[::-1]
n=int(input()) 
print(is_pallindrome(n))           

         

               
            
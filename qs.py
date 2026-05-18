N=int(input())
for _ in range(N):
    l1=list(map(int,input().split()))
    N=len(l1)
    l1.sort()
    for i in l1:
        print(i)
N=int(input())
add=0
add1=0
for _ in range(N):
    l1=list(map(int,input().split()))
    if len(l1) != 2:
        print()
        break
    add+=l1[0]
    add1+=l1[1]
    if add>add1:
        a=add-add1
        print("1",a)
        break
    else:
        b=add1-add
        print("2",b)    
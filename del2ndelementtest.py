def check_boxes(boxes):
    a=list(boxes)
    #b=[]
    i = 0
    while i <= len(a) - 3:
    #for i in range(len(a)-2):
        if a[i]+a[i+1]+a[i+2]>60:
            del a[i+1]
            #b.append((a[i],a[i+2]))
        else:
            i+=1
    return a
boxes=map(int,input().split())
print(check_boxes(boxes))
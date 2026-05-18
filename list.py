#Primitive data type : fix size eg:int,float,char,bool,longetc.
#Non primitive data type : variable size eg:list,tuple,dictonaries,setsetc
# data structure :store our data in such a way that data stores in optimal manner
#string store multiple char not multiple entities , to solve this prob array developed
#arrays store only homogenous data, to solve this list comes it stores heterogenous data 

#What is list:
#A list in python is an ordered,mutable,and indexed collection that allowa duplicates.
#It is written in square brackets
#Can store mixed data (int,float,string,etc)

#hashcode value:
my_list=[10,20,30,40,50,"Mehak"]
#print(my_list)   # result of this known as hashcode values:
print(my_list[0])    #all these are not right way to print a list we use loop for that 
print(my_list[1])
print(my_list[2])
print(my_list[3])
print(my_list[4])
print(my_list[5])

#Updating elements:
my_list[5]="Spiderman"
print(my_list)

#Adding elements
my_list.append("Shine")
print(my_list)

my_list.insert(2,40)
print(my_list)
#Removing elements:
#my_list.remove(40)
#my_list.remove(40)
print(my_list)
del my_list[4]
print(my_list)
print(len(my_list))

nums=[5,3,2,1,9,10,15,17]
print("The list im Ascending order is",nums.sort())
nums.sort()
print("The list in Ascending order is", nums)

nums.sort(reverse=True)
print("The list in descending order is", nums)

nums.reverse()
print(nums)
nums=[5,3,2,1,9,10,15,17]
print(nums[0:6:2])    #starting:ending:steps  

#find the second largest number:
def second_largest(nums):
    a=list(set(nums)) #first remove duplicate elemnts by creating a set coz we want only one second largest num as 78comes 2 times
    a.sort()
    if len(a)<2:
        return None
    return a[-2]
nums=[10,20,4,45,78,99,20,34,78]
print("Second Largest is :", second_largest(nums))
def reverse_list(ist):
    return ist[::-1]   # start empty → but since step is -1, Python starts from the end (5)   , step-1 ,right to left
nums=[1,2,3,4,5]
print("Reversed is",reverse_list(nums))

#Print that pairs whose sum equals to 6:
def findpairs(ist,target):
    pairs=[]
    for i in range(len(ist)):
        for j in range(i+1,len(ist)):
            if ist[i]+ist[j]==target:
                pairs.append((ist[i],ist[j])) 
    return pairs

nums=[1,5,7,-1,5] 
target=6
print("Pairs with sum",target, " ", findpairs(nums,target))         

#Print that pairs whose sum equals to 6:
def findpairs(ist,target):
    pairs=[]
    for i in range(len(ist)):
        for j in range(i+1,len(ist)):
            if ist[i]+ist[j]==target:
                pairs.append((count(ist[i],ist[j]))) 
    return pairs

nums=[1,5,7,-1,5] 
target=6
print("Pairs with sum",target, " ", findpairs(nums,target))           
#36. Write a Python program to find the largest element in a list.
nums=[23,67,89,90,56,43,12]
nums.sort()
print(nums[6])
#37. Write a Python program to remove duplicates from a list.
nums=[78,90,87,78]
nums=list(set(nums))
print(nums)
#38. Write a Python program to find the second largest element in a list.
nums=[23,67,89,90,56,43,12]
nums.sort()
print(nums[5])
#39. Write a Python program to count even and odd numbers in a list
even=0
odd=0
num=[65,90,87,23,86]
for i in num:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("even numbers in a list : ",even)
print("odd numbers in a list : ",odd)    
#40. Write a Python program to find the sum of all elements in a list.
count=0
num=[65,90,87,23,86]
for i in num:
    count+=i
print(count)

#41. Write a Python program to reverse a list without using reverse() function.
num=[65,90,87,23,86]
print(str(num[::-1]))
#42. Write a Python program to check whether a list is palindrome.
num=[65,90,87,90,65]
if num==str(num[::-1]):
    print("p")
else:
    print("not")    
#43. Write a Python program to merge two sorted lists into one sorted list.
#44. Write a Python program to pass a list to a function and return the sum of its elements        
    
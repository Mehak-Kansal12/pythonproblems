#Dictionery in python:
#A dictionary in python is a collection of key value pairs
#It is used to store data in a way that allows fast retrevial based on keys
student={
    "name":"Mehak",
    "age":19,
    "course":"AIFT"
} 
print(student)
#characterristic:it follow unordered
#after python 3.7 it follow insertion order (means jis order mai likha vese ii print)
#indexing occurs on keys
#mutuable
#not stored duplicate keys
#Acessing elemnts in dictionary with help of keys
student={
    "name":"Mehak",
    "age":19,
    "course":"AIFT"
} 
# print(student["name"])
# print(student.get("age"))
#adding key :
#student["email"]="mehak8564.beaift@chitkara.edu.in"
#updating value of existing key
# student["age"]=35
# print(student)
# student.clear()  #clears all values in dict
# print(student)
#student.pop("age")
#print(student)   error
#del student["course"]
#print(student)
for key in student.keys():
    print(key)
for mk in student.values():
    print(mk)
for key,value in student.items():
    print(key,":",value)    
def freq_count(nums):
    freq={}
    for n in nums:
        freq[n]=freq.get(n,0)+1
    return freq
arr=[1,1,2,2,3,3,3,3,4,4,5,6] 
print(freq_count(arr))   
students={
    "Mehak":100,
    "NISCH":96,
    "Parth":89,
    "nariene":20
}   
brilliant=max(students,key=students.get)
print("brilliant student is ",brilliant,"Marks are :",students[brilliant])     
def freq_count(str):
    freq={}
    for n in str:
        freq[n]=freq.get(n,0)+1
    return freq
str1=['p','r','o','g','r','a','m','m','i','n','g']
print(freq_count(str1))    
d1={
    "a1":4,
    "a2":2
}
d2={
    "a1":9,
    "a3":5
}
print((d1|d2))
def freq_count(str):
    freq={}
    for n in str:
        freq[n]=freq.get(n,0)+1
    return freq
str1=['I','AM','MHK','MHK','I','a','m','m','i','n','g']
print(freq_count(str1))
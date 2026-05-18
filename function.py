#A Function is a block of code that performs a specific task:
# it helps in code reusibility. eg: sum function we use sum function again & again rather than using print(a+b):
#def is used to create a function 
#def function_name(parameters):
 #   function body 
  #  return value    
def greet(name):
      return f"hello,{name}!"
print(greet("mehak"))  

nums=[10,20,30]
print(len(nums))
print(max(nums))
print(min(nums))
print(sum(nums))  

def square(x):
    return x*x
print(square(5))#calling function

def add(a,b):
    return a+b
res=add(10,20)
print("The sum is",res)

def add(a,b):
    return a+b
res=add(int(input("Enter value 1st:", )),int(input("Enter value 2nd:", )))
print("The sum is",res)



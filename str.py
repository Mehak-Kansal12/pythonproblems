s1="Hello"
s2='World'
s3='''Mehak'''
print(s1)
print(s2)
print(s3)
s4='''This is a multiline comment'''
print(s4)

#String indexing/Slicing:
s="mehakk"
print(s[0])
print(s[2:])
print(s[:4])
print(s[2:1])

#String operations:
s1='Mehak'
s2='Kansal'
print(s1+ " " +s2)
print(s1*5)
print("n" in s2)

s="Parth Jain"
print(s.upper())
print(s.lower())
print(s.strip())  #removes the extra space
print(s.replace("Parth","ABC"))
#print(s.len())

#string formatting:
name:"Neeraj"
age=300
print(f"My name is {name} and I am {age} years old")
print("My name is {} and I am {} years old" .format(name,age))
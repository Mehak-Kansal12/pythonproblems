#Create a dictionary of 5 students with marks. Find average marks.
dict={
    "Mehak":100,
    "ramn":90,
    "ebadat":95,
    "hitesh":83,
    "alica":76
}
count=0
for values in dict.values():
    count+=values
    a=len(dict)
print("avg marks :",(count)/a)
#Write a program to check if two dictionaries are equal.


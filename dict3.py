#Write a Python code to remove duplicate values from a dictionary
dict={
    "name":"mehk",
    "name":"mehk",
    "name2":"alica"
}
dict=set(dict.values())
print(dict)
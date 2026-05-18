#Write a program to generate squares of numbers using a for loop with an iterator
num=int(input("Enter a number:"))
for i in range (1,100):
    num=num*num
    print(f"the square of num is {num}")
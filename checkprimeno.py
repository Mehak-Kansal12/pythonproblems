#Write a program to check whether a number is prime using a while-else.
a=int(input("Enter a number"))
i=1
while (a%1)==0 and (a%a)==0:
    print(f"{a}is prime number")
else:
    print(f"{a} is not prime number")
    i+=1 
#Write a program that prints numbers from 1 to 10 but skips 5 using contin
#Write a program to check if a number is positive or negative.
""" num=int(input("Enter a number :"))
if num>0:
    print(f"{num} is postive")
else:
    print(f"{num} is negative") """
#9. Write a Python program that simulates a simple login system with a stored username and
#password. Use if-else to check credentials.
""" UN="santhosh"
PW="ssss"
a=input(f"enter user name:")
b=input(f"enter password:")
if a==UN and b==PW:
    print("you are logged in")
else:
    print("wrong credentials") """
""" a=int(input(f"enter first number:"))
b=int(input(f"enter 2nd number:"))
c=input(f"enter operator")
if c=="+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="*":
    print(a*b)
else:
    print(a/b) """
#Create a list of fruits: ["apple", "banana"]. Append "mango" to the list and print the final list.
""" a=["apple", "banana"]
a.append("mango")
print(a) """
#Ask the user to enter 3 favorite colors one by one. Append each to a list and display the list.
""" b=[]
for i in range(3):
    a=input(f"Enter three colours:{i}")
    b.append(a)
print(b)
 """
 #Create an empty list. Append the square of numbers from 1 to 5 into it using a loop. Print the list.
num=[]
for i in range(1,6):
    a=i**2
    num.append(a)
print(num)
#4. Append Numbers Based on Condition.From the range 1 to 20, append only numbers divisible by 3 into a list. Print the final list.
num=[]
for i in range(1,21):
    if i%3==0:
        num.append(i)
print(num)

        

    

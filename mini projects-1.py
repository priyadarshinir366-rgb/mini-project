"""import random

numbers = random.randint(1,100)
attempts = 0

print("numbers guessing game")
print("Guess the numbers between 1 and 100")

while True:
    Guess = int(input("Enter your Guess:"))
    attempts+=1

    if Guess < numbers:
        print("Too Low! Try again")

    elif Guess > numbers:
        print("Too High! Try again")

    else:
        print("Congrats")
        print(" You Guessed the number in", attempts,"attempts")

        break"""

"""# multiplication for single number 
n = int(input("Enter the number"))
print("multiplication of table", n)

for i in range(1,11):
    print(n,"x",i,"=",n*i)"""

"""n = int(input("Enter the range"))
for i in range(1, n+1):
 print("/n table of",i)

 for j in range(1,11):
  print(i,"x",j,"=",i*j)"""

"""# Simple login system 

username = "PRIYA"
password = "Priya@123"

u = input("Enter Username:")
p = input("Enter Password:")

if u==username and p==password:
    print("Login Suceessfully!")

else:
    print("Invalid username and password")"""

"""#login system

username = "Priya"
password = "Priya@123"

attempts = 3

while attempts>0:
    u=input("Enter username")
    p=input("Enter password")

    if u==username and p==password:
        print("Login Sucessfull!")
        break
    else:
        attempts-=1
        print("wrong detials attempt left",attempts)

        if attempts==0:
            print("Account Locked!")"""

"""n = 5
for i in range(n):
    print("*" *n)

n = 5
for i in range(1, n+1):
    print("*" *i)

n = 5
for i in range(n, 0, -1):
    print("*" *i)

n = 5
for i in range(n):
    print(" "*(n-i-1)+"*" *(2*i+1))

n = 5
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()"""

n = 4
num = 1
for i in range(1, n+1):
    for j in range(i):
        print(num, end="")
        num+=1
    print()






"""num1 = float(input("Enter first number"))
num2 = float(input("Enter Second number"))
    
print("Simple Calculator")
print("1. Add")
print("2. Sub")
print("3. Multipy")
print("4. Division")

ch = int(input("Select Opertator:(1-4)"))
if ch == 1:
        print("Result :", num1+num2)
elif ch == 2:
        print("Result:", num1-num2)
elif ch == 3:
        print("Result:", num1*num2)
elif ch == 4:
        print("Result:",num1/num2)
else:
        print("Invalid Choice")"""

"""class Bank:
    def __init__(self, bal=0):
        self.bal = bal
    
    def deposit(self, amt):
        self.bal += amt

    def withdrawl(self, amt):
        if amt <= self.bal:
            self.bal -= amt
        else:
            print("Insuffient Balance:")

    def show(self):
        print("Balance:", self.bal)

acc = Bank(5000)

acc.deposit(2000)
acc.withdrawl(1000)
acc.show()







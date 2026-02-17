#simple calculator

num1 = float(input("Enter the first number"))
num2 = float(input("Enter the Second number"))

print("Select Operator:")
print("+ Addition")
print("- Subraction")
print("* Multiplication")
print("/ Division")

Op = input("Enter the Operator(+, -, *,  /)")
if Op == "+":
    print("Result:",num1+num2)
elif Op == "-":
    print("Result:",num1-num2)
elif Op == "*":
    print("Result:",num1*num2)
elif Op == "/":
    if num2==0:
        print("Error: Division by Zero")
    else: 
        print("Result:",num1/num2)
else: 
 print("Invalid Operator")

#simple area and perimeter Calculator

print("Choose a Shape:")
print("1. Rectangle")
print("2. Triangle")
print("3. Circle")

Choice = input("Enter the choice(1/2/3):")

if Choice == "1":
    length = float(input("Enter length"))
    width = float(input("Enter width"))
    area = length*width
    perimeter = 2*(length+width)
    print("Area:",area)
    print("Perimeter:",perimeter)

elif Choice == "2":
    Side = float(input("Enter Side"))
    area = Side*Side
    perimeter = 4*Side
    print("Area:",area)
    print("Perimeter:",perimeter) 

elif Choice == "3":
    r = float(input("Enter r"))
    area = 3.14*r*r
    perimeter = 2*3.14*r
    print("Area:",area)
    print("Perimeter:",perimeter)

else:
    print("Invalid Choice")

#Temprature Converter

print("Temperature Converter")
print("1. Celsius To Fahrenheit")
print("2. Fahrenheit To Celsius")

Choice =int(input("Enter your Choice (1 0r 2)"))

if Choice == 1:
    c = float(input("Enter Temperature in Celsius"))
    f = c*(9/5)+32
    print("Temperature in Fahrenheit:",f)

elif Choice == 2:
    f = float(input("Enter Temperature in Fahrenheit"))
    c = (f-32)*5/9
    print("Temperature in Celsius:",c)

else:
    print("Invalid Choice")




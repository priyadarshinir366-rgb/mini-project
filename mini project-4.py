"""def add(a,b): return a+b
def sub(a,b): return a-b
def multiply(a,b): return a*b
def division(a,b): 
    if b == 0:
        print("Error")
    else:
        return a/b
def even(n): return n%2==0
def reverse(s): return s[::-1]

print(add(5,3))
print(sub(5,3))
print(multiply(5,3))
print(division(10,0))
print(even(2))
print(reverse("Priya"))"""

"""class library():
    def __init__(self):
        self.books = []

    def add(self,book):
        self.books.append(book)

    def show(self):
        print("book:",self.books)    

    def issue(self,book):
        if book in self.books:
            self.books.remove(book)
            print("Available")
        else:
            print("Not Available")

lib = library()
lib.add("C")
lib.add("C+")
lib.show()
lib.issue("C")
lib.show()"""

class Employee:
    def __init__(self,name,salary):
        self.name= name
        self.salary= salary

    def net_salary (self):
        return self.salary+ 0.3*self.salary-0.05*self.salary

emp_list =[]
while True:
        print("\n 1. Add 2.View 3.Exit")

        ch = input("Enter the choice")

        if ch=="1":
            name = input("Enter Name")
            salary = float(input("Basic Salary:"))
            emp_list.append(Employee(name, salary)) 

        elif ch=="2":
            for e in emp_list:
                print(e.name, "Net Salary", e.net_salary())

        elif ch=="3":
            break
        else:
            print("Invalid choice")


              


    

    

    
        


    

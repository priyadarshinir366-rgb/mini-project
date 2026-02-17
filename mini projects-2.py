"""#student marks manager
students = {}

while True:  
  print("\n 1. Add Student")
  print("2. View Student")
  print("3. exit")

  ch = input("Enter Choice")

  if ch == "1":
    rollno = input("Roll no")
    name = input("name")
    marks = list(map(int, input("Enter marks(space separated):").split()))
    students[rollno] = (name, marks)
    print("student addedd")

  elif ch == "2":
    for r, (n,m) in students.items():
      print("\n Rollno:", r)
      print("Name:", n)
      print("Total:", sum(m))
      print("Average:", sum(m)/len(m))

  elif ch == "3":
    print("Thank YOU")
    break 
  
  else:
    print("Invalid Choice")"""

"""contacts = {}

while True:
    print("\n 1. Add Students")
    print("2. View Students")
    print("3. Exit")

    ch = input("Enter Choice")

    if ch == "1":
        name = input("Enter Name:")
        phone = input("Enter Phone number:")
        contacts[name]= phone
        print("Contacts Saved")

    elif ch == "2":
            for (name, phone) in contacts.items():
                print("Name:", name)
                print("Phone Number:", phone)

    elif  ch == "3":
            print("Thank you")
            break 

    else:
            print("Invalid choice")"""

"""text = input("Enter a Sentence:")
words = text.lower().split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word]+=1
    else:
        frequency[word] = 1

        print("\nWord count frequency:")
        for word, count in frequency.items():
            print(f"{word}: {count}")"""
students = {}

def addStudent():
    id = input("Enter ID:")

    if id in students:
        print("Student ID already exists.")
        return
    
    name = input("Enter name of the student:")
    students[id] = name
    print("Student added succesfully")

def viewStudents():
    if not students:
        print("No students")
        return

    for id, name in students.items():
        print(f"ID: {id}  Name: {name}")

def searchStudent():
    id = input("Enter ID:") 

    if id in students:
        print(f"Name: {students[id]}")     
    else:
        print("Not found")   

def updateStudent():
    id = input("Enter ID:")

    if id in students:
        print("Leave blank to keep the old value.")

        name = input("Enter New Name")

        if name:
            students[id] = name
            print("Updated")
        else:
            print("Not found")                

def deleteStudent():
    id = input("Enter ID:")

    if id in students:
        del students[id]
        print("Deleted")
    else:
        print("Not Found")


while True:
    print("1. Add 2. View 3. Search 4. Update 5. Delete 6. Exit")
    choice = input("Enter Choice: ")

    if choice == '1':
        addStudent()
    elif choice == '2':
        viewStudents()
    elif choice == '3':
        searchStudent()    
    elif choice == '4':
        updateStudent()
    elif choice == '5':
        deleteStudent()
    elif choice == '6':
        print("Exiting.....")
        break
    else:
        print("Invalid choice")                    


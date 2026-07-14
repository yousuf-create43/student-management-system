students={}

# prints the menu of the student management stystem
while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Highest Marks")
    print("7. Lowest Marks")
    print("8. Average Marks")
    print("9. Exit")
    choice = int(input("Enter your choice: "))
# takes the input of student name and marks    
    if choice == 1:
       name=input("enter the name :")
       marks= int(input("enter student marks: "))
       students[name]=marks
    print(students) 
 # prints the dictionary         
    if choice == 2:
        for student in students:
            print( student,students[student])
 # Search for a student in the dictionary           
    if choice== 3:
        name=input("enter the student name :")
        if name in students:
            print("student found")
            print(students[name])
        else:
            print("student not found") 
# Update the marks of an existing student               
    if choice == 4:
        name=input("enter the student name:")
        if name in students:
            new_marks=int(input("enter the new marks:"))
            students[name]=new_marks    
            print("marks updated succesfully")
            print(students)
        else:
            print("student not found")    
# Delete a student from the dictionary            
    if choice == 5:
        name=input("enter the student name:").strip()
        if name in students:
            del students[name]
            print("student deleted successfully")
        else:
            print("student not found")  
# Find the student with the highest marks   
    if choice == 6:
        first_student = next(iter(students))
        highest_marks=students[first_student]
        highest_student=first_student
        for student in students:
            if students[student]>highest_marks:
                highest_marks=students[student]
                highest_student=student

        print("highest marks:",highest_marks)
        print("highesr student:",highest_student)
# Find the student with the lowest marks
    if choice == 7:
        first_student = next(iter(students))
        lowest_marks=students[first_student]
        lowest_student=first_student
        for student in students:
            if students[student]<lowest_marks:
                lowest_marks=students[student]
                lowest_student=student

        print(" lowest marks:",lowest_marks)
        print(" lowest student:",lowest_student)
# Calculate the average marks of all students
    if choice == 8:
        total=0
        count=0
        for student in students:
            total+=1
            count+=1
        average=total/count    
        print("total=",total)
        print("count=",count)
        print("average=",average) 
# Exit the program
    if choice == 9:
        print("THANK YOU")
        break       

                
            
            
                           
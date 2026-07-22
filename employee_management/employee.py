employee = {}

def load_data():
    try:
        f = open("employees.txt", "r")

        for line in f:
            data = line.strip().split(",")

            emp_id = int(data[0])
            name = data[1]
            department = data[2]
            salary = int(data[3])

            employee[emp_id] = {
                "name": name,
                "department": department,
                "salary": salary
            }

        f.close()

    except FileNotFoundError:
        pass

def save_data():

    f = open("employees.txt", "w")

    for emp_id in employee:
        name = employee[emp_id]["name"]
        department = employee[emp_id]["department"]
        salary = employee[emp_id]["salary"]

        f.write(f"{emp_id},{name},{department},{salary}\n")

    f.close()

def add_employee():
    
    name = input("Enter employee name: ")
    emp_id = int(input("Enter employee ID: "))
    salary = int(input("Enter salary: "))
    department = input("Enter department: ")

    employee[emp_id] = {
        "name": name,
        "salary": salary,
        "department": department
    }
    save_data()
    print("Employee added successfully.")

def display_employees():
    for emp_id in employee:
        print(employee[emp_id])

def search_employee():
    
    emp_id=int(input("enter the emp_id:"))
    if emp_id in employee:
        print("employee is found")
        print(employee[emp_id])
    else:
        print("employee not found")    

def update_employee():
    emp_id=int(input("enter the emp_id:"))
    if emp_id in employee:
        new_name=input("enter new employee name:")
        employee[emp_id]["name"]=new_name
        print("name updated successfully")
        save_data()
        print(employee)
        
    else:
        print("emplyoee id not found")    

def delete_employee():
    emp_id=int(input("enter the emp_id:"))
    if emp_id in employee:
        del employee[emp_id]
        print("deleted successfully")
        save_data()
        print(employee)
    else:
        print("id not found")  
          

def highest_salary():
    if not employee:
        print("No employees found.")
        return

    first_employee = next(iter(employee))
    highest_salary = employee[first_employee]["salary"]
    highest_employee = first_employee

    for emp_id in employee:
        if employee[emp_id]["salary"] > highest_salary:
            highest_salary = employee[emp_id]["salary"]
            highest_employee = emp_id

    print("\n===== Employee With Highest Salary =====")
    print("Employee ID :", highest_employee)
    print("Name        :", employee[highest_employee]["name"])
    print("Department  :", employee[highest_employee]["department"])
    print("Salary      :", employee[highest_employee]["salary"])

def lowest_salary():
    if not employee:
            print("No employees found.")
            return
    
    first_employee = next(iter(employee))
    lowest_salary = employee[first_employee]["salary"]
    lowest_employee = first_employee
    
    for emp_id in employee:
            if employee[emp_id]["salary"] < lowest_salary:
                lowest_salary = employee[emp_id]["salary"]
                lowest_employee = emp_id
    
    print("\n===== Employee With Highest Salary =====")
    print("Employee ID :", lowest_employee)
    print("Name        :", employee[lowest_employee]["name"])
    print("Department  :", employee[lowest_employee]["department"])
    print("Salary      :", employee[lowest_employee]["salary"])
    
    
def average_salary():
    if not employee:
        print("No employees found.")
        return

    total_salary = 0

    for emp_id in employee:
        total_salary += employee[emp_id]["salary"]

    average = total_salary / len(employee)

    print("\n===== Average Salary =====")
    print("Average Salary :", average)

load_data()
  
    

while True:
    print("===== Employee Management System =====")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Highest Salary")
    print("7. Lowest Salary")
    print("8. Average Salary")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_employee()
    elif choice == 2:
        display_employees()
    elif choice == 3:
        search_employee()
    elif choice == 4:
        update_employee()
    elif choice == 5:
        delete_employee()
    elif choice == 6:
        highest_salary()
    elif choice == 7:
        lowest_salary()
    elif choice == 8:
        average_salary()
    elif choice == 9:
       print("Thank you for using Employee Management System.")
       print("Data saved successfully.")
       break

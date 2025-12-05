from CollegeEmployee import CollegeEmployee
from Faculty import Faculty
from Student import Student

def main():
    employees = []
    faculty_list = []
    students = []
    
    print("Welcome to the College Personnel Entry System")
    
    while True:
        print("\nEnter data type:")
        print(" C - College Employee")
        print(" F - Faculty")
        print(" S - Student")
        print(" Q - Quit and display")
        choice = input("Your choice: ").upper()
        
        if choice == 'Q':
            break
        
        elif choice == 'C':
            if len(employees) >= 4:
                print("ERROR: You can only enter 4 College Employees.")
            else:
                emp = CollegeEmployee()
                emp.set_data()
                employees.append(emp)
                
        elif choice == 'F':
            if len(faculty_list) >= 3:
                print("ERROR: You can only enter 3 faculty members.")
            else:
                fac = Faculty()
                fac.set_data()
                faculty_list.append(fac)
                
        elif choice == 'S':
            if len(students) >= 7:
                print("ERROR: You can only enter 7 students.")
            else:
                stu = Student()
                stu.set_data()
                students.append(stu)
                
        else:
            print("Invalid input. Please enter C, F, S, or Q.")
            
    print("\n\n====== FINAL REPORT ======\n")
    
    print("=== College Employees ===\n")
    if employees:
        for e in employees:
            e.display()
    else:
        print(" No College Employee records entered.")
        
    print("\n=== Faculty ===\n")
    if faculty_list:
        for f in faculty_list:
            f.display()
    else:
        print(" No Faculty records entered.")
        
    print("\n=== Students ===\n")
    if students:
        for s in students:
            s.display()
    else:
        print(" No Student records entered.")
        
    print("\n===== END OF REPORT =====")
    
if __name__== "__main__":
    main()
                    
        
# PSEUDOCODE — CollegeList

BEGIN PROGRAM

    CREATE empty list employees
    CREATE empty list faculty_list
    CREATE empty list students

    DISPLAY "Welcome to the College Personnel Entry System"

    WHILE TRUE
        DISPLAY menu:
            C - College Employee
            F - Faculty
            S - Student
            Q - Quit and display

        GET user input as choice (uppercase)

        IF choice == 'Q'
            EXIT loop

        ELSE IF choice == 'C'
            IF employees list size < 4
                CREATE new CollegeEmployee object
                CALL objects set_data() method
                ADD object to employees list
            ELSE
                DISPLAY "Only 4 College Employees allowed"

        ELSE IF choice == 'F'
            IF faculty_list size < 3
                CREATE new Faculty object
                CALL objects set_data() method
                ADD object to faculty_list
            ELSE
                DISPLAY "Only 3 Faculty allowed"

        ELSE IF choice == 'S'
            IF students list size < 7
                CREATE new Student object
                CALL objects set_data() method
                ADD object to students list
            ELSE
                DISPLAY "Only 7 Students allowed"

        ELSE
            DISPLAY "Invalid Input"

    END WHILE


    DISPLAY newline + "====== FINAL REPORT ======"

    DISPLAY "=== College Employees ==="
    IF employees list is empty
        DISPLAY "No records entered"
    ELSE
        FOR each employee in employees
            CALL employee.display()

    DISPLAY "=== Faculty ==="
    IF faculty_list is empty
        DISPLAY "No records entered"
    ELSE
        FOR each faculty in faculty_list
            CALL faculty.display()

    DISPLAY "=== Students ==="
    IF students list is empty
        DISPLAY "No records entered"
    ELSE
        FOR each student in students
            CALL student.display()

    DISPLAY "===== END OF REPORT ====="

END PROGRAM
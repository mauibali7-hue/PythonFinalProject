from Person import Person 

class CollegeEmployee(Person):
    def __init__(self):
        super().__init__()
        self.ssn = ""
        self.salary = 0.0
        self.department = ""

    def set_data(self):
        super().set_data()
        self.ssn = input("SSN: ")
        self.salary = float(input("Salary: "))
        self.department = input("Department: ")

    def display(self):
        print(
            f"{self.first_name} {self.last_name}, {self.address}, ZIP: {self.zip_code}, Phone: {self.phone}, "
            f"SSN: {self.ssn}, Salary: ${self.salary:.2f}, Dept: {self.department}"
        )

from CollegeEmployee import CollegeEmployee

class Faculty(CollegeEmployee):
    def __init__(self):
        super().__init__() 
        self.tenured = False

    def set_data(self):
        super().set_data()
        t = input("Is tenured (Y/N): ").strip().upper()
        self.tenured = (t == "Y")

    def display(self):
        status = 'Yes' if self.tenured else 'No'
        print(
            f"{self.first_name} {self.last_name}, {self.address}, ZIP: {self.zip_code}, Phone: {self.phone}, "
            f"SSN: {self.ssn}, Salary: ${self.salary:.2f}, Dept: {self.department}, Tenured: {status}"
        )

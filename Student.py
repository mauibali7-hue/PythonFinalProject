from Person import Person

class Student(Person):
    def __init__(self):
        super().__init__()
        self.major = ""
        self.gpa = 0.0

    def set_data(self):
        print("\nEnter Student Information:")
        super().set_data()
        self.major = input("Major: ")
        self.gpa = float(input("GPA: "))

    def display(self):
        print(
            f"{self.first_name} {self.last_name}, {self.address}, ZIP: {self.zip_code}, Phone: {self.phone}, Major: {self.major}, GPA: {self.gpa:.2f}")

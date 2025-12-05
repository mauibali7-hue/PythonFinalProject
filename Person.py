class Person:
    def __init__(self):
        self.first_name = ""
        self.last_name = ""
        self.address = ""
        self.zip_code = ""
        self.phone = ""

    def set_data(self):
        self.first_name = input("First name: ")
        self.last_name = input("Last name: ")
        self.address = input("Street address: ")
        self.zip_code = input("ZIP code: ")
        self.phone = input("Phone number: ")

    def display(self):
        print(f"{self.first_name} {self.last_name}, {self.address}, ZIP: {self.zip_code}, Phone: {self.phone}")

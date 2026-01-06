class Student:
    def display_details(self):
        print("Student details")

class Guardian(Student):
    def display_details(self):
        super().display_details() #Here super() helps to retrieve data from parent class
        print("Guardian details")
guardian=Guardian()
guardian.display_details()

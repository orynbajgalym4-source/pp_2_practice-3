class Parents():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print_info(self):
        print(f"Parent Name: {self.name}, Age: {self.age}")
class Student(Parents):
    def __init__(self,gpa,shool):
        self.gpa=gpa
        self.school=shool
    def print_info(self):
        print(f"GPA: {self.gpa}, School: {self.school}")
student1=Student(3.5,"High School")
student1.print_info()

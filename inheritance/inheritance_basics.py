class Parents():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print_info(self):
        print(f"Parent Name: {self.name}, Age: {self.age}")
class Student(Parents):
    pass
student1=Student("Galym",18)
student1.print_info()

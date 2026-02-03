class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print_info(self):
        print(f"Parent Name: {self.name}, Age: {self.age}")

class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

class icpcstudent(Student):
  def __init__(self, fname, lname,years, codeforces_rank, country):
    super().__init__(fname, lname,years)
    self.codeforces_rank = codeforces_rank
    self.country = country
icpc_student1 = icpcstudent("Anna", "Smith",18, 1200, "USA")
icpc_student1.print_info()
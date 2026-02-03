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

x = Student("Mike", "Olsen", 2019)


class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

  def welcome(self):
    print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)
x = Student("Mike", "Olsen", 2019)
x.welcome()


class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)
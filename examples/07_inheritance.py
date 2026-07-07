"""
หัวข้อ 7: Python Inheritance
Student สืบทอดจาก Person และใช้ super() เรียก __init__ ของ parent
"""

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)


class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)  # เรียก __init__ ของ parent
        self.graduationyear = year

    def welcome(self):
        print("Welcome", self.firstname, self.lastname,
              "to the class of", self.graduationyear)


if __name__ == "__main__":
    x = Student("Mike", "Olsen", 2019)
    x.printname()  # method ที่สืบทอดมาจาก Person
    x.welcome()    # method ของ Student เอง

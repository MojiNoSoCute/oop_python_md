"""
หัวข้อ 6: Python Class Methods
แสดงตัวอย่าง instance method, classmethod, staticmethod
"""

class Person:
    population = 0  # class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.population += 1

    def greet(self):  # instance method (ใช้ self)
        print("Hello my name is " + self.name)

    @classmethod
    def from_birth_year(cls, name, birth_year, current_year=2026):
        age = current_year - birth_year
        return cls(name, age)  # cls แทน class ตัวเอง

    @staticmethod
    def is_adult(age):
        return age >= 18


if __name__ == "__main__":
    p1 = Person("John", 36)
    p1.greet()  # Hello my name is John

    p2 = Person.from_birth_year("Alice", 2000)  # ใช้ classmethod สร้าง object
    print(p2.name, p2.age)  # Alice 26

    print(Person.is_adult(15))  # False (ไม่ต้องสร้าง object ก็เรียกได้)
    print(Person.population)    # 2

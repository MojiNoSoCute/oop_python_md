"""
หัวข้อ 3: Python __init__ Method
__init__() คือ constructor ที่ถูกเรียกอัตโนมัติเมื่อสร้าง object ใหม่
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


if __name__ == "__main__":
    p1 = Person("John", 36)
    print(p1.name)  # John
    print(p1.age)   # 36

    p2 = Person("Jane", 28)
    print(p2.name, p2.age)  # Jane 28

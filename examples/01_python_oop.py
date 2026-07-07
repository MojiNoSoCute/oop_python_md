"""
หัวข้อ 1: Python OOP
สรุปแนวคิดพื้นฐาน OOP ผ่านตัวอย่าง class ง่าย ๆ ที่แสดงหลักการหลักทั้ง 4:
Encapsulation, Inheritance, Polymorphism, Abstraction
"""

class Animal:
    """Abstraction: ซ่อนรายละเอียดภายใน ผู้ใช้เห็นแค่ method make_sound()"""
    def __init__(self, name):
        self._name = name  # Encapsulation: ใช้ _name แทนการเข้าถึงตรง ๆ

    def make_sound(self):
        raise NotImplementedError("subclass ต้อง override method นี้")


class Dog(Animal):  # Inheritance: สืบทอดจาก Animal
    def make_sound(self):
        return f"{self._name}: Woof!"


class Cat(Animal):  # Inheritance: สืบทอดจาก Animal
    def make_sound(self):
        return f"{self._name}: Meow!"


if __name__ == "__main__":
    animals = [Dog("Rex"), Cat("Whiskers")]
    for a in animals:
        # Polymorphism: เรียก method เดียวกัน (make_sound) แต่ผลลัพธ์ต่างกันตาม class
        print(a.make_sound())

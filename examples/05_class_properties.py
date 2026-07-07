"""
หัวข้อ 5: Python Class Properties
Properties คือ attribute ที่เก็บข้อมูลของ object
รวมตัวอย่างการใช้ @property เป็น getter/setter
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class PersonWithProperty:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("name ห้ามว่าง")
        self._name = value


if __name__ == "__main__":
    p1 = Person("John", 36)
    print(p1.age)   # 36

    p1.age = 40      # แก้ไขค่า
    print(p1.age)    # 40

    del p1.age       # ลบ property
    # print(p1.age)  # จะเกิด AttributeError เพราะถูกลบไปแล้ว

    p2 = PersonWithProperty("Somchai")
    print(p2.name)      # Somchai
    p2.name = "Somsri"  # เรียกผ่าน setter
    print(p2.name)      # Somsri

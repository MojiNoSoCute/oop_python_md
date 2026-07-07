"""
หัวข้อ 4: Python self Parameter
self ใช้อ้างอิงถึง instance ปัจจุบัน ชื่อ self เป็นธรรมเนียมนิยม
(ตัวอย่างด้านล่างใช้ชื่ออื่นเพื่อแสดงว่าไม่จำเป็นต้องใช้คำว่า self ก็ได้ แต่ไม่แนะนำ)
"""

class Person:
    def __init__(mysillyobject, name, age):
        mysillyobject.name = name
        mysillyobject.age = age

    def myfunc(abc):
        print("Hello my name is " + abc.name)


# ตัวอย่างที่แนะนำ: ใช้ self ตามธรรมเนียม
class PersonRecommended:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfunc(self):
        print("Hello my name is " + self.name)


if __name__ == "__main__":
    p1 = Person("John", 36)
    p1.myfunc()  # Hello my name is John

    p2 = PersonRecommended("Mary", 25)
    p2.myfunc()  # Hello my name is Mary

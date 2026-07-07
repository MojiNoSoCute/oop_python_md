"""
หัวข้อ 2: Python Classes/Objects
Class คือ blueprint, Object คือ instance ที่สร้างจาก class
"""

class MyClass:
    x = 5


if __name__ == "__main__":
    # สร้าง object จาก class
    p1 = MyClass()
    print(p1.x)  # 5

    # สร้างอีก object หนึ่ง (คนละตัวกับ p1)
    p2 = MyClass()
    p2.x = 100
    print(p1.x, p2.x)  # 5 100  -> object แต่ละตัวแยกจากกัน

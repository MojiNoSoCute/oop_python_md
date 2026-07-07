"""
หัวข้อ 8: Python Polymorphism
Method ชื่อเดียวกัน (move) แต่ให้ผลลัพธ์ต่างกันตาม class
"""

class Car:
    def move(self):
        print("Drive!")


class Boat:
    def move(self):
        print("Sail!")


class Plane:
    def move(self):
        print("Fly!")


if __name__ == "__main__":
    for vehicle in (Car(), Boat(), Plane()):
        vehicle.move()  # แต่ละ object ตอบสนองต่างกัน แม้เรียก method ชื่อเดียวกัน

    # ตัวอย่าง built-in polymorphism ของ len()
    print(len("Hello"))        # 5   -> string
    print(len(["a", "b", "c"]))  # 3 -> list
    print(len({"a": 1, "b": 2}))  # 2 -> dict

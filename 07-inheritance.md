[← กลับหน้าหลัก](README.md)

# 7. Python Inheritance

**Inheritance** ช่วยให้เราสร้าง class ใหม่ (child/derived class) ที่สืบทอด properties และ methods จาก class เดิม (parent/base class)

```python
class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

# Student สืบทอดจาก Person
class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)  # เรียก __init__ ของ parent
        self.graduationyear = year

    def welcome(self):
        print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

x = Student("Mike", "Olsen", 2019)
x.welcome()
```

## จุดสำคัญ
- ใช้ `super()` เพื่อเรียกใช้ method ของ parent class
- ช่วยลดการเขียนโค้ดซ้ำซ้อน (DRY - Don't Repeat Yourself)

📄 **ไฟล์ตัวอย่าง:** [`examples/07_inheritance.py`](examples/07_inheritance.py)

---

[← กลับหน้าหลัก](README.md)

[← กลับหน้าหลัก](README.md)

# 4. Python self Parameter

- `self` คือ parameter ตัวแรกของ method ใน class ที่ **อ้างอิงถึง instance ปัจจุบัน**
- ใช้เพื่อเข้าถึง attributes และ methods ของ class นั้น ๆ
- ต้องมีเสมอใน instance method แต่ **ไม่ต้องส่งค่าตอนเรียกใช้** (Python ส่งให้อัตโนมัติ)
- ชื่อ `self` เป็นเพียงธรรมเนียมนิยม สามารถตั้งชื่ออื่นได้ แต่ไม่แนะนำ

```python
class Person:
    def __init__(mysillyobject, name, age):
        mysillyobject.name = name
        mysillyobject.age = age

    def myfunc(abc):
        print("Hello my name is " + abc.name)

p1 = Person("John", 36)
p1.myfunc()  # Hello my name is John
```

📄 **ไฟล์ตัวอย่าง:** [`examples/04_self_parameter.py`](examples/04_self_parameter.py)

---

[← กลับหน้าหลัก](README.md)

[← กลับหน้าหลัก](README.md)

# 3. Python __init__ Method

`__init__()` เป็น **constructor** ที่ Python เรียกใช้อัตโนมัติทุกครั้งที่มีการสร้าง object ใหม่ ใช้สำหรับกำหนดค่าเริ่มต้นให้กับ properties ของ object

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 36)
print(p1.name)  # John
print(p1.age)   # 36
```

📄 **ไฟล์ตัวอย่าง:** [`examples/03_init_method.py`](examples/03_init_method.py)

---

[← กลับหน้าหลัก](README.md)

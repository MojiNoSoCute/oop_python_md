[← กลับหน้าหลัก](README.md)

# 6. Python Class Methods

- **Method** คือฟังก์ชันที่อยู่ภายใน class ใช้กำหนดพฤติกรรมของ object
- Method แรกต้องมี `self` เสมอ

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello my name is " + self.name)

p1 = Person("John", 36)
p1.greet()  # Hello my name is John
```

## ประเภทของ method ใน class

| ประเภท | Decorator | Argument แรก |
|---|---|---|
| Instance method | - | `self` |
| Class method | `@classmethod` | `cls` |
| Static method | `@staticmethod` | ไม่มี |

📄 **ไฟล์ตัวอย่าง:** [`examples/06_class_methods.py`](examples/06_class_methods.py)

---

[← กลับหน้าหลัก](README.md)

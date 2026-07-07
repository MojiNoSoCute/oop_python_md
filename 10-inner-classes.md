[← กลับหน้าหลัก](README.md)

# 10. Python Inner Classes

**Inner Class (Nested Class)** คือ class ที่ถูกกำหนดไว้ภายใน class อื่น ใช้เมื่อ class ย่อยมีความเกี่ยวข้องกับ class หลักเท่านั้น และไม่จำเป็นต้องใช้แยกที่อื่น

```python
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.engine = self.Engine()  # สร้าง object จาก inner class

    class Engine:
        def start(self):
            print("Engine started")

my_car = Car("Toyota", "Corolla")
my_car.engine.start()  # Engine started
```

## ข้อดี
- จัดกลุ่มโค้ดที่เกี่ยวข้องกันไว้ด้วยกัน
- ซ่อนรายละเอียดการทำงานภายในที่ไม่จำเป็นต้องเปิดเผยสู่ภายนอก

📄 **ไฟล์ตัวอย่าง:** [`examples/10_inner_classes.py`](examples/10_inner_classes.py)

---

[← กลับหน้าหลัก](README.md)

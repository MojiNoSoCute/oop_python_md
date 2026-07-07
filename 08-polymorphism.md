[← กลับหน้าหลัก](README.md)

# 8. Python Polymorphism

**Polymorphism** หมายถึงความสามารถของ method/function ที่ **มีชื่อเดียวกัน แต่ให้ผลลัพธ์ต่างกัน** ขึ้นอยู่กับ class ที่เรียกใช้

```python
class Car:
    def move(self):
        print("Drive!")

class Boat:
    def move(self):
        print("Sail!")

class Plane:
    def move(self):
        print("Fly!")

for vehicle in (Car(), Boat(), Plane()):
    vehicle.move()  # แต่ละ object ตอบสนองต่างกัน แม้เรียก method ชื่อเดียวกัน
```

> ตัวอย่างอื่น: ฟังก์ชัน built-in อย่าง `len()` ก็เป็น polymorphism เพราะทำงานได้ทั้งกับ string, list, dictionary ฯลฯ

📄 **ไฟล์ตัวอย่าง:** [`examples/08_polymorphism.py`](examples/08_polymorphism.py)

---

[← กลับหน้าหลัก](README.md)

# Python OOP — สรุปจาก W3Schools

สรุปเนื้อหาการเรียนรู้ Python Classes และ Object-Oriented Programming (OOP) โดยอ้างอิงจาก [W3Schools Python OOP Tutorial](https://www.w3schools.com/python/python_classes.asp)

แต่ละหัวข้อแยกเป็นไฟล์ของตัวเอง คลิกที่ชื่อหัวข้อเพื่อเปิดอ่าน และมีไฟล์ตัวอย่างโค้ด Python ที่รันได้จริงอยู่ในโฟลเดอร์ [`examples/`](examples/)

## สารบัญ

| # | หัวข้อ |
|---|---|
| 1 | [Python OOP](01-python-oop.md) |
| 2 | [Python Classes/Objects](02-classes-objects.md) |
| 3 | [Python __init__ Method](03-init-method.md) |
| 4 | [Python self Parameter](04-self-parameter.md) |
| 5 | [Python Class Properties](05-class-properties.md) |
| 6 | [Python Class Methods](06-class-methods.md) |
| 7 | [Python Inheritance](07-inheritance.md) |
| 8 | [Python Polymorphism](08-polymorphism.md) |
| 9 | [Python Encapsulation](09-encapsulation.md) |
| 10 | [Python Inner Classes](10-inner-classes.md) |

---

## โครงสร้างไฟล์

```
.
├── README.md                     ← หน้าหลัก (ไฟล์นี้)
├── 01-python-oop.md
├── 02-classes-objects.md
├── ...
├── 10-inner-classes.md
└── examples/                     ← ไฟล์ตัวอย่างโค้ด Python ที่รันได้จริง
    ├── 01_python_oop.py
    ├── 02_classes_objects.py
    ├── ...
    └── 10_inner_classes.py
```

รันไฟล์ตัวอย่างได้ด้วยคำสั่ง เช่น:
```bash
python3 examples/07_inheritance.py
```

---

## สรุปภาพรวม

```
Class (blueprint)
 ├── __init__()        → กำหนดค่าเริ่มต้น (constructor)
 ├── self               → อ้างอิงถึง instance ปัจจุบัน
 ├── Properties         → ข้อมูลของ object
 ├── Methods            → พฤติกรรมของ object
 ├── Inheritance        → สืบทอดจาก class อื่น (super())
 ├── Polymorphism       → method ชื่อเดียวกัน ผลลัพธ์ต่างกัน
 ├── Encapsulation      → ห่อหุ้ม/จำกัดการเข้าถึงข้อมูล (_ , __)
 └── Inner Class        → class ซ้อนภายใน class
```

## อ้างอิง
- [W3Schools - Python Classes/Objects](https://www.w3schools.com/python/python_classes.asp)
- [W3Schools - Python Inheritance](https://www.w3schools.com/python/python_inheritance.asp)
- [W3Schools - Python Polymorphism](https://www.w3schools.com/python/python_polymorphism.asp)

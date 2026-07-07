[← กลับหน้าหลัก](README.md)

# 5. Python Class Properties

- **Properties** คือตัวแปร (attributes) ที่เก็บข้อมูลของ object
- สามารถแก้ไข ลบ หรือเพิ่ม properties ได้โดยตรง

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("John", 36)

# แก้ไขค่า
p1.age = 40

# ลบ property
del p1.age

# ลบ object ทั้งหมด
del p1
```

## Getter/Setter ด้วย `@property`

```python
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value
```

📄 **ไฟล์ตัวอย่าง:** [`examples/05_class_properties.py`](examples/05_class_properties.py)

---

[← กลับหน้าหลัก](README.md)

[← กลับหน้าหลัก](README.md)

# 9. Python Encapsulation

**Encapsulation** คือการห่อหุ้มข้อมูล (attributes) ไว้ภายใน class และจำกัดการเข้าถึงจากภายนอก เพื่อป้องกันการแก้ไขข้อมูลโดยไม่ตั้งใจ

## ระดับการเข้าถึงใน Python (โดยธรรมเนียม ไม่ใช่การบังคับจริง)

| รูปแบบ | ความหมาย |
|---|---|
| `name` | Public — เข้าถึงได้ทั่วไป |
| `_name` | Protected — ควรใช้เฉพาะภายใน class/subclass |
| `__name` | Private — เข้าถึงจากภายนอกได้ยากขึ้น (name mangling) |

```python
class Person:
    def __init__(self, name, age):
        self.name = name        # public
        self._age = age         # protected
        self.__ssn = "123-45"   # private

    def get_ssn(self):
        return self.__ssn

p1 = Person("John", 36)
print(p1.get_ssn())  # เข้าถึงผ่าน method เท่านั้น
```

📄 **ไฟล์ตัวอย่าง:** [`examples/09_encapsulation.py`](examples/09_encapsulation.py)

---

[← กลับหน้าหลัก](README.md)

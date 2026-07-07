"""
หัวข้อ 9: Python Encapsulation
แสดง public, protected (_name), private (__name) attribute
"""

class Person:
    def __init__(self, name, age, ssn):
        self.name = name        # public
        self._age = age         # protected (ตามธรรมเนียม)
        self.__ssn = ssn        # private (name mangling)

    def get_ssn(self):
        return self.__ssn


if __name__ == "__main__":
    p1 = Person("John", 36, "123-45-6789")

    print(p1.name)        # John        -> เข้าถึงได้ตรง ๆ
    print(p1._age)        # 36          -> เข้าถึงได้ แต่ไม่ควรทำจากภายนอก
    print(p1.get_ssn())   # 123-45-6789 -> ต้องเข้าถึงผ่าน method

    try:
        print(p1.__ssn)   # จะ error เพราะถูก name-mangle เป็น _Person__ssn
    except AttributeError as e:
        print("Error:", e)

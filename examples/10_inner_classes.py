"""
หัวข้อ 10: Python Inner Classes
Engine เป็น inner class ที่อยู่ภายใน Car
"""

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.engine = self.Engine()  # สร้าง object จาก inner class

    class Engine:
        def start(self):
            print("Engine started")

        def stop(self):
            print("Engine stopped")


if __name__ == "__main__":
    my_car = Car("Toyota", "Corolla")
    print(my_car.brand, my_car.model)  # Toyota Corolla
    my_car.engine.start()              # Engine started
    my_car.engine.stop()               # Engine stopped

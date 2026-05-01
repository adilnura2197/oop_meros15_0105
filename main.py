class Food:
    def __init__(self, name, calories, weight):
        self.name = name
        self.calories = calories
        self.weight = weight

    def prepare(self):
        print("Ovqat tayyorlanmoqda")


class FastFood(Food):
    def __init__(self, name, calories, weight, price, time):
        super().__init__(name, calories, weight)
        self.price = price
        self.time = time

    def prepare(self):
        super().prepare()
        print(f"Tez tayyor bo‘ladi: {self.time} daqiqa")

    def serve(self):
        print(f"Narxi: {self.price} so‘m")


f1 = FastFood("Burger", 500, "300g", 25000, 10)

f1.prepare()
f1.serve()

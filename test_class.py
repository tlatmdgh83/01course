car = "소나타"
speed = 0

def accel(speed):
    return speed + 10

car_speed = accel(speed)
print(car, car_speed)

class Car:
    def __init__(self, name, speed, color):
        self.name = name
        self.speed = speed
        self.color = color
    
    def accel(self):
        self.speed = self.speed + 20

car1 = Car("소나타", 10, "blue")
car2 = Car("그랜저", 20, "red")
car3 = Car("GV", 30, "pink")

car1.accel()
car2.accel()
car3.accel()
print(car1.name, car1.speed, car1.color)
print(car2.name, car2.speed, car2.color)
print(car3.name, car3.speed, car3.color)

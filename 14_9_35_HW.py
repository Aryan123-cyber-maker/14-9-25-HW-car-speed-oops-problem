class Car:
    def __init__(self):
        self._speed = 0

    def accelerate(self, value):
        self._speed = min(self._speed + value, 200)

    def brake(self, value):
        self._speed = max(self._speed - value, 0)

    def get_speed(self):
        return self._speed

car = Car()
car.accelerate(50)
print(car.get_speed())  
             
car.accelerate(160)
print(car.get_speed())  
    
car.brake(30)
print(car.get_speed())  
    
car.brake(200)
print(car.get_speed()) 

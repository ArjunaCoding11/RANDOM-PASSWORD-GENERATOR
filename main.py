class vehicle:
    def __init__(self,speed,mil):
        self.speed = speed
        self.mil = mil

v = vehicle(200,18)
print("Speed of the car is",v.speed)
print("The mileage of the car is",v.mil)

class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed  = max_speed
        self.mileage = mileage

node1x = Vehicle(240, 18)


print(f"Model max speed: {node1x.max_speed}")
print(f"Model mileage: {node1x.mileage}")
class Vehicle: 
  def __init__(self, brand): 
    self.brand = brand 
    
  def move(self): 
    print("The vehicle is moving")
    
class Car(Vehicle): 
  def move(self): 
    print("The car is driving!!")
    
class Boat(Vehicle): 
  def move(self): 
    print("The boat is sailing!!")
    
car1 = Car("Ferrari")
car1.move()
boat1 = Boat("Yahama")
boat1.move()
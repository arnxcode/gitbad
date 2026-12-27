print("Your Car Log Quiz!! \n\n")
class Car:
  def __init__(self, speed, color):
    self.speed = speed
    self.color = color.strip().lower()

  def car_color(self):
     
    if self.color in ("red", "blue", "yellow"):
      return self.color

    return "You're unlucky Bro!! \n Cant guess correctly for once!!!"
      
    

  def car_speed(self):

    if self.speed < 500:
      return self.speed
      
    return "Speed is too high Bro!! \n You dont remember your logs!!"
    
    

class TriCar(Car):
  
  def __init__(self, speed, color, tyres):
    super().__init__( speed, color)
    self.tyres = tyres 

  def car_tyres(self):

    if self.tyres == 3: 
      return self.tyres 
    
    return "Not allowed!! \n You can even remember your car tyre log!!"
      

speed = float(input("Whats your car speed? \n"))  
color = input("Whats it color? \n").strip().lower()
tyres = int(input("How many tyres does it have? \n"))
            

Car1 = TriCar(speed, color, tyres)
print(f"Your TriCar has {Car1.car_tyres()} tyres")
print(f"Your car has a {Car1.car_color()} color!!")
print(f"It has a speed of {Car1.car_speed()} km per hour!!")
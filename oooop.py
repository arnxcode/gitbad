class Pet: 
  def __init__(self, name, age): 
    self.name = name 
    self.age = age 
  
  def show(self): 
    print(f"I am a {self.name} and I am {self.age} years old")
   
  def speak(self):
    print("I dont know what to say")
    
  
class Dog(Pet):
  def __init__(self, name, age, color):
    super().__init__(name, age)
    self.color = color 
    
  def show(self): 
    print(f"I am a {self.name} and I am {self.age} years old and I am {self.color}")
  
  
  def speak(self): 
    print("Bark")
  
class Cat(Pet): 
  def speak(self): 
    print("Meow")
    
  
p = Pet("Grey", 16)
p.show()
c = Cat("Gin", 21)
c.speak() 
d = Dog("Bin", 89, "Red")
d.show()


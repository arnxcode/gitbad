#Object Oriented Programming 

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def get_age(self):
        return self.age
    
    def set_age(self, age):
        self.age = age
        
d = Dog("Tim", 45)
d.set_age(6889)
print(d.get_age())


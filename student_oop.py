class Student: 
  def __init__(self, name, age, school): 
    self.name = name 
    self.age = age 
    self.school = school 
  
  def student_name(self): 
    return self.name 
  
  def student_age(self):
    return self.age
  
  def student_school(self):
    return self.school
    
  def introduce(self): 
    print(f"My name is {self.name} \n I am {self.age} years old. \n I study at {self.school}")
    
student1 = Student("Arnold", 15, "MASESCO")
print(student1.introduce())

  
  
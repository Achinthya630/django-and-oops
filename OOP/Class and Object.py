
# Here we are creating an instance variable brand that belongs only to the object that is created. 
# To create a class variable, we have to declare it before like the variable vehicle

class Car:
  vehicle = "car"
  def drive(self):
    print("I am a ", self.vehicle)
    print("I drive a ", self.brand)


c = Car()
c.brand = "BMW"
c.drive()

# We can create a constructor using the __init__ keyword. We should pass self and the varible that we are constructing and self.variable_name = variable_name acts as "this".

class Bike:

  def __init__(self, brand):
    self.brand = brand

  def ride(self):
    print("I ride a ", self.brand)

b = Bike("Royal Enfield")
b.ride()


# The way we instantiated the methods till now is an example of INSTANCE METHODS. These methods must have an object created and then called through that object.
# Python has 2 other types:

# CLASS METHOD
# This would belong to the class, and can be called by using the class name

class Student:
  @classmethod
  def role(cls): # we have to include the "cls" as an argument to the class method.
    print("I am a student")

Student.role()

# STATIC METHOD
# This would not belong to any class or object, can be called directly

class Teacher:
  @staticmethod
  def role():
    print("Teacher teaches the student")

Teacher.role()
t = Teacher()
t.role()

# This doesn't mean we can just call the function. We have to either use the class name or create an object of that class and call the function
# Inheritance in python is done by passing the parent class to the child class 
# The passing of the class looks like passing a argument


class Animal:
  def sound(self):
    print("Animal makes sound")

class Dog(Animal):
  def bark(self):
    print("Dog barks")

d = Dog()
d.sound()
d.bark()
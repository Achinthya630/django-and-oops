class Animal:
  def speak(self):
    print("Animal makes sound")

class Dog(Animal):
  def speak(self):
    print("Dog barks")


class Cat(Animal):
  def speak(self):
    print("Cat meows")


c = Cat()
c.speak()

d = Dog()
d.speak()

# method overriding is done automatically - it uses "DUCK TYPING", if it belongs to that class it calls that class's method
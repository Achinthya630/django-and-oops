# Python doesn't use private/public and other keywords, it uses name mangling

class Employee:
  def __init__(self,salary):
    self.__salary = salary

  @property
  def salary(self):
    return self.__salary

  @salary.setter
  def salary(self,value):
    self.__salary = value

e = Employee(50000)
print(e.salary)
e.salary = 100000
print(e.salary)



# The getter and setter are NOT FUNCTION, they should not print but rather return the value or set the value
# The @property is the getter tag and the @variable_name.setter is the setter tag
# the variable name has to be the same name as the getter 




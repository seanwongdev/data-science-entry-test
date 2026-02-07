#task1: class defined
class Car:
   #initialize attributes
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
     
   #define method describe car
    def describe_car(self):
        print(self.year, self.make, self.model)

   

#task2: create instance of car class
my_car = Car("Toyota", "Corolla", 2020)
#call method
my_car.describe_car()
   
   
   
   
   
   
"""
Task 1
- Define a class named Car with attributes: make, model, year
- Initialize these attributes in the __init__ method
- Add a method named describe_car() that prints information about the car as "Year Make Model"
"""


# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
# - Make: Toyota, Model: Corolla, Year: 2020

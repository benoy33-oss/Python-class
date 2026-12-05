# create a class
"""class student:
    grade = 10
    print("Hi i am a student of class grade", grade)

# create an object
object = student()"""

# create a class
"""class Vehicle:
    #create a init method
    def __init__(self, max_speed, mileage):

        # bind the arguments
        self.max_speed = max_speed
        self.mileage = mileage

#Object creation
modelX = Vehicle(240, 18)

#access the variables inside init method
print("Model Max Speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)"""

class Parrot:
    species = "bird"
    def __init__(self, name, age):

        self.name = name
        self.age = age

leo = Parrot("Leo", 10)
lily = Parrot("Lily", 13)
ruby = Parrot("Ruby", 15)
print("Parrot Details: ",leo.name, leo.age)
print("Details of Parrot 1: {}".format(leo.species))
print("{} is {} years old".format(lily.name, lily.age))
print("{} is {} years old".format(ruby.name, ruby.age))
        


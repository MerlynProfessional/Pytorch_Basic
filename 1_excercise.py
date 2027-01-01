class Dog:
    def speak(self):
        print("Woof")

# Dog().speak()

class Cat  : 
    def __init__(self, name):
        self.name =name

    def speak(self):
        print(self.name + " says meow")



# Cat("Oufu").speak()

class Animal :
    def eat (self):
        print("yum")

class Bird(Animal):
    def fly (self):
        print("Flap Flap")

# Bird().fly()
# Bird().eat()

class Vehicle :
    def __init__(self):
        self.wheels =4

class Car(Vehicle):
    def __init__(self, color):
        super().__init__()
        self.color=color

my_car=Car("red")
print(my_car.color)
print(my_car.wheels)
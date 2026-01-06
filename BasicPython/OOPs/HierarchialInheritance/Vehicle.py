class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Bike(Vehicle):
    def ride(self):
        print("Bike ride")

class Car(Vehicle):
    def drive(self):
        print("Car ride")
bike1=Bike()
bike1.ride()
bike1.start()
car1=Car()
car1.drive()
car1.start()
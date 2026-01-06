class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def drive(self):
        print("Car ride")

class MusicSystem:
    def playmusic(self):
        print("Music plays")

class SmartCar(Car,MusicSystem):
    def autopilot(self):
        print("Autopilot Enable")
smartcar1=SmartCar()
smartcar1.start()
smartcar1.drive()
smartcar1.autopilot()
smartcar1.playmusic()
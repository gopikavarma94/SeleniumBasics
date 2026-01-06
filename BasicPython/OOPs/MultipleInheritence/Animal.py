class Animal:
    def speak(self):
        print("Animal makes sound")
    def walk(self):
        print("Animal walks")

class Dog:
    def bark(self):
        print("Dog barks")

class Puppy(Animal,Dog):
    def speak(self):
        print("Puppy weeps")
puppy1=Puppy()
puppy1.bark()
puppy1.speak()
puppy1.walk()
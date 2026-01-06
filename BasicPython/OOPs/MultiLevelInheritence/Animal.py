class Animal:
    def speak(self):
        print("Animal makes sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")
dog1=Dog()
dog1.speak()
dog1.bark()

class Puppy(Dog):
    def speak(self):
        print("Puppy weeps")
puppy1=Puppy()
puppy1.speak()
puppy1.bark()
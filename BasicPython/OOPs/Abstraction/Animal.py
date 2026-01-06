from abc import ABC, abstractmethod


class Animal(ABC):   #Here Animal is the abstract class
    @abstractmethod
    def makesound(self):
        pass

class Cat(Animal):
    def makesound(self):
        print("Meow")
cat1=Cat()
cat1.makesound()
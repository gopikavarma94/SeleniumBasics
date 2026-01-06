from BasicPython.OOPs.SingleLevelInheritance.Animal import Animal


class Dog(Animal):
    def bark(self):
        print("Dog barks")
dog1=Dog()
dog1.speak()
dog1.bark()
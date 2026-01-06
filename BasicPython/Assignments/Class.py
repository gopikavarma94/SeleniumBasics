"""class Person:
    def __init__(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def greet(self):
        print("Hello my name is",self.name)
        print("I am",self.age, "years old")
        print("I live in city",self.city)
person1=Person("Gopika",30,"Thrissur")
person1.greet()"""

class Average_Calculation:
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    def avg(self):
       d= (self.a+self.b+self.c)/3
       return d
calc=Average_Calculation(3,4,5)
print("Average is",calc.avg())
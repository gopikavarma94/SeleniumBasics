class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print_det(self):
        print(self.name)
        print(self.age)
class Student(Person):
    def __init__(self,name,age,score,grade):
        super().__init__(name,age)
        self.score=score
        self.grade=grade
    def print_det(self):
        super().print_det()
        print(self.score)
        print(self.grade)
student1=Student("Gopika",30,50,'B')
student1.print_det()
person1=Person("Tom",25)
person1.print_det()

class Sports(Student):
    def __init__(self, name, age, score, grade,sportscore,sportname):
        super().__init__(name, age,score,grade)
        self.sportscore=sportscore
        self.sportname=sportname
    def print_det(self):
        super().print_det()
        print(self.sportscore)
        print(self.sportname)
sport1=Sports("Alice",30,50,'A',34,'Badminton')
sport1.print_det()




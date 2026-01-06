class Student:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def num(self):
        print(self.x)
        print(self.y)
studentdata=Student(10,30) #Objectcreation
studentdata.num()
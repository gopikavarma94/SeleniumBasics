class Student:
    school_name="ABC HighSchool" #instance variable
    def __init__(self,x,y): #here x and y are class variables
        self.x=x
        self.y=y
    def num(self):
        print(self.x)
        print(self.y)
        print(Student.school_name)
studentdata=Student(10,30) #Objectcreation
studentdata1=Student(3,4)
studentdata.num()
studentdata1.num()
studentdata.x= 20
Student.school_name="XYZ"
studentdata.num()
studentdata1.num()
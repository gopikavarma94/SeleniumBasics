class Person:
    def __init__(self,name,age):
        self.name=name
        self._age=age #protected variable
        self.__ssn="30" #private variable
    def get_ssn(self):
        return self.__ssn
    def set_ssn(self,new_ssn):
        self.__ssn=new_ssn
person1=Person("Gopika","30")
print(person1.name)
print(person1.get_ssn())
person1.set_ssn("35")
print(person1.get_ssn())

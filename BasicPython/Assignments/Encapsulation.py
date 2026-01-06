"""class BankAccount:
    def __init__(self,name,accnt_no,balance):
        self.name=name
        self.accnt_no=accnt_no
        self.__balance=balance   #privateVariable
    def get_balance(self):
        return self.__balance
    def set_balance(self,new_bal):
        self.__balance=new_bal
bank1=BankAccount("Gopika",123456,500)
print(bank1.name)
print(bank1.accnt_no)
print(bank1.get_balance())
bank1.set_balance("1000")
print("New balance",bank1.get_balance())"""

class Employee:
    def __init__(self,name,age,salary,dept):
        self.name=name
        self.age=age
        self.__salary=salary
        self.dept=dept
    def details(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Salary",self.__salary)
        print("Dept",self.dept)
employee1=Employee("Gopika",30,5000,"Electronics")
employee1.details()
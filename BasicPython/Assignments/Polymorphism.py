class Calculator:
    def adder(self,*args):
        if len(args)==2:
            print("Sum of 2 numbers",args[0]+args[1])
        elif len(args)==3:
            print("Sum of 3 numbers", args[0]+args[1]+args[2])
        else :
            print("Invalid entry")
sum1=Calculator()
sum1.adder(3,4)
sum1.adder(5,6,7)


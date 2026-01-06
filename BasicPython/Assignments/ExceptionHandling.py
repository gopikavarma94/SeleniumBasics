class Calculator:
    def calc(self,a,b):
        symbol=input("Enter the operator(+,-,*,/)")
        try:
            if symbol=='/':
                if b==0:
                    raise ZeroDivisionError('Division by zero is not allowed')
                return a / b
            elif symbol=='+':
                return a+b
            elif symbol=='-':
                return a-b
            elif symbol=='*':
                return a*b
            else :
                print("Invalid entry!")
        except ZeroDivisionError as e:
            print("Exception is caught", e)
            raise
        except TypeError as x:
            print("Exception is caught", x)

cal=Calculator()
print(cal.calc(15,0))
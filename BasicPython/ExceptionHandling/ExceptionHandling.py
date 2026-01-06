def division(a,b):
    try:
        if b==0:
            raise ZeroDivisionError('Division by zero is not allowed')
        return a / b
    except ZeroDivisionError as e:
        print("Exception is caught",e)
        raise
    except TypeError as x:
        print("Exception is caught",x)
    else:
        print('No exceptions caught')
    finally:
        print('Finally')


print(division(5,2))
print(division(7,'a'))


def add(x,y):
    z = x + y
    return z
result=add(2,6)
print(result)

def arithmetic_op(a,b):
    return a+b,a-b,a*b,a/b
sum,diff,prod,quo=arithmetic_op(10,2)
print(sum)
print(diff)
print(prod)
print(quo)

add = lambda x, y: x + y

print("Lambda add:", add(5, 3))
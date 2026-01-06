s={3,4,5}
print(s)
s1={}
print(s1)

tuple1=(1,2,3)
s.add(tuple1)
print(s)

list1=[1,2,3]
s.update(list1)
print(s)
s.clear()
print(s)

x=frozenset([1,2,3])
print(x)
print (type(x))
x.add(list1)

import random
a=set()
b={}
print(type(a),type(b))

a={2,5,4,2,6,4}
a.add(7)
a.remove(7)
a.discard(9)
print(a)
for i in a:
    print(i)
print(len(a))
if 5 in a:
    print(True)
b={5,8,7,6,11,1}
print(a)
print(b)
print(a.union(b))
print(a|b)

print(a.intersection(b))
print(a & b)

print(a.symmetric_difference(b))
print(a ^ b)
print(a.difference(b))
print(a-b)
print(b.difference(a))
print(b-a)
      
import random
a=()
b=tuple()
print(a,b)
Student=[random.randint(1,100) for i in range(10)]
Student=tuple(Student)
print(Student)
for i in Student:
    if i < 50:
        print("Student has failed",i)

    else:
        print("Student has passed",i)












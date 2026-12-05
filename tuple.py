A=[1,2,3,4,5]
B=list()
import random 
C=tuple(random.randint(1,20) for i in range(10))
D=dict()
A=tuple(A)
A=list(A)
print(type(A),type(B),type(C),type(D))


student="_Ranveer","13","math","ranveer@gmail.com","sweden"
print(student,type(student))
name,age,subject,email,country=student
print(name,age,subject,email,country)
print(C)
print(C[2:7])
print(C[0:-1:2])
A=[[1,2,7],[3,4,8],[5,6,9]]
B=[[6,5,9],[4,3,8],[2,1,7]]
C=[[1,6],[2,5],[3,4]]
for i in C:
        print(i)

print(A+B)

import random
D=[]
for row in range(3):
        temp=[]
        for col in range(3):
                temp.append(random.randint(1,9))
        D.append(temp)


print(D)        

E=[[0,0,0],[0,0,0],[0,0,0]]

for i in range(3):
    for j in range(3):
        E[i][j]=A[i][j]-B[i][j]

print(E)


E=[[0,0,0],[0,0,0],[0,0,0]]

for i in range(3):
    for j in range(3):
        E[i][j]=B[i][j]-A[i][j]

print(E)
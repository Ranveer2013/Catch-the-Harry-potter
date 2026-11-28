import random
A=[[1,2],[3,4]]
for i in A:
    for j in i:
        print(j)

print(A[0][0])

B=[]
for i in range(2):
    temp=[]
    for j in range(2):
        print(i,j)
        temp.append(random.randint(1,9))

    B.append(temp)
print(A)
print(B)

C=[]

for i in range(2):
    temp=[]
    for j in range(2):
        temp.append(0)

    C.append(temp)

#adding to matrix
for i in range(2):
    for j in range(2):
        C[i][j]=A[i][j]+B[i][j]

print(C)

D=[random.randint(1,20) for i in range(10)]
print(D)

print(D[0::2])
print(D[2:7])
print()
import random

#S=Students
S=[]

for i in range(10):
    #G=Grade
    G=[]
    for j in range (4):
        G.append(random.randint(1,100))



    S.append(G)

print(S)






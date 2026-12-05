A=[[1,2],[3,4],[5,6]]
B=[[6,5],[4,3],[2,1]]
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
                
        
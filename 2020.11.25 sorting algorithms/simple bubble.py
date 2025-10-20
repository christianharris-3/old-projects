import random

listt = []
for a in range(20):
    listt.append(random.randint(0,20))

print(listt)    
done = False

while not done:
    print(listt)
    sort = True
    sortedd = 0
    for a in range(19-sortedd):
        if listt[a]>listt[a+1]:
            temp = listt[a]
            listt[a] = listt[a+1]
            listt[a+1] = temp
            sort = False
            print(listt)
    sortedd-=1
    if sort:
        done = True 

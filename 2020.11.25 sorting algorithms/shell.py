import pygame,random

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
done = False

def draw(tick):
    if tick%1 == 0:
        screen.fill((0,0,0))
        for a in range(len(listt)):
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,listt[a]*-1,1,800))
        pygame.display.update()
    return tick+1
listt = []
for a in range(800):
    listt.append(random.randint(0,750))
    
tick = 0
checks = 0
count = 400
sort = 1
tic=0
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        done = True
while count!=1:
    checks+=1
    for a in range(round(800-count-0.49)):
        if listt[a]>listt[a+count]:
            temp = listt[a]
            listt[a] = listt[a+count]
            listt[a+count] = temp
            tick = draw(tick)
        checks+=1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
    tic+=1
    if tic%3==0:
        count=round(count/2)
count = 1
while count<799:
    checks+=1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    if listt[count]>listt[count+1]:       
        for a in range(count,0,-1):
            if listt[a]>listt[a+1]:
                temp = listt[a]
                listt[a] = listt[a+1]
                listt[a+1] = temp
                checks+=1
            else:
                checks+=1
                break
            tick = draw(tick)
    checks+=1
    count+=1
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('shell sort = swaps: ',tick,' checks: ',checks)

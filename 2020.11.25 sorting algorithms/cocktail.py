import pygame,random

width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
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
for a in range(width):
    listt.append(random.randint(0,750))
mincount = 0
maxcount = width-1
checks = 0
tick = 0
while mincount<maxcount:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    for a in range(mincount,maxcount):
        if listt[a]>listt[a+1]:
            temp = listt[a]
            listt[a] = listt[a+1]
            listt[a+1] = temp
            tick = draw(tick)
        checks+=1
    maxcount-=1
    for a in range(maxcount,mincount,-1):
        if listt[a]<listt[a-1]:
            temp = listt[a]
            listt[a] = listt[a-1]
            listt[a-1] = temp
            tick = draw(tick)
        checks+=1
    mincount+=1
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('cocktail sort = swaps: ',tick,' checks: ',checks)

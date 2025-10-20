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
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,800,1,listt[a]*-1))
        pygame.display.update()
    return tick+1
listt = []
for a in range(width):
    listt.append(random.randint(0,750))
count = 0  
tick = 0
checks = 0
while count<width-1:
    checks+=1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    tcount = count
    minn = listt[tcount]
    minnc = tcount
    while tcount<width:
        if minn>listt[tcount]:
            minn = listt[tcount]
            minnc = tcount
        tcount+=1
        checks+=1
    tick = draw(tick)
    temp = listt[count]
    listt[count] = listt[minnc]
    listt[minnc] = temp
    count+=1
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('selection sort = swaps: ',tick,' checks: ',checks)

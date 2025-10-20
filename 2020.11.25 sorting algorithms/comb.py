import pygame,random

width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

def draw(tick):
    if tick%10 == 0:
        screen.fill((0,0,0))
        for a in range(len(listt)):
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,listt[a]*-1,1,800))
        pygame.display.update()
    return tick+1
listt = []
for a in range(width):
    listt.append(random.randint(0,750))
 
tick = 0
checks = 0
count = round(width/2)
sort = 1
while sort!=0:
    checks+=1
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    while count!=1:
        checks+=1
        for a in range(round(width-count-0.49)):
            if listt[a]>listt[a+count]:
                temp = listt[a]
                listt[a] = listt[a+count]
                listt[a+count] = temp
                tick = draw(tick)
            checks+=1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
        count=round(count/2)
    sort = 1
    count = width-1
    while sort!=0:
        checks+=1
        sort = 0
        for a in range(count):
            if listt[a]>listt[a+1]:
                temp = listt[a]
                listt[a] = listt[a+1]
                listt[a+1] = temp
                tick = draw(tick)
                sort+=1
            checks+=1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
        count-=1
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('comb sort = swaps: ',tick,' checks: ',checks)

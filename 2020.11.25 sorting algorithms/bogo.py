import pygame,random

width = int(input('what is the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

def draw(tick,lis):
    if tick%1000== 0:
        screen.fill((0,0,0))
        for a in range(len(lis)):
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,lis[a],2,800))
        pygame.display.update()
    return tick+1
listt = []
for a in range(width):
    listt.append(random.randint(0,750))

def sort(lis,checks):
    nlis = []
    while lis != []:
        ran = random.randint(0,len(lis)-1)
        nlis.append(lis[ran])
        lis.pop(ran)
    q = 0
    for a in nlis:
        if q>a:
            checks+=1
            return nlis,False,checks
        checks+=1
        q = a
    return nlis,True,checks
    




    
tick = 0
checks = 0
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    listt,done,checks = sort(listt,checks)
    tick = draw(tick,listt)
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,2,listt[a]*-1))
pygame.display.update()
print('swaps: ',tick,' checks: ',checks)

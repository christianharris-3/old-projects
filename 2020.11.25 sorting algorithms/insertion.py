import pygame,random,time

width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

def pp(alist):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,0,0))
    for a in range(len(listt)):
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(a,listt[a]*-1,2,800))
    pygame.display.update()
        
def draw(tick):
    time.sleep(0.1)
    if tick%1 == 0:
        screen.fill((255,0,0))
        for a in range(len(listt)):
            pygame.draw.rect(screen,(0,0,0),pygame.Rect(a,listt[a]*-1,2,800))
        pygame.display.update()
    return tick+1
listt = []
for a in range(width):
    listt.append(random.randint(0,750))

count = 1
tick = 0
checks = 0
while count<width-1:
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
print('insertion sort = swaps: ',tick,' checks: ',checks)

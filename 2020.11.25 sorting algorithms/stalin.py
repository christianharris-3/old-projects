import pygame,random

pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
done = False

def draw(tick):
    if tick%1 == 0:
        screen.fill((0,0,0))
        for a in range(len(listt)):
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,800,2,listt[a]*-1))
        pygame.display.update()
    return tick+1

def check(count,tick,done):
    if not done:
        if count < len(listt)-1:
            if listt[count]>listt[count+1]:
                del listt[count+1]
                tick = draw(tick)
                count,tick,done = check(count,tick,done)
            else:
                count+=1
        else:
            done = True
    return count,tick,done
        
listt = []
for a in range(800):
    listt.append(random.randint(0,750))

tick = 0
checks = 0
count = 0
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    count,tick,done = check(count,tick,done)
    
screen.fill((0,0,0))
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,2,listt[a]*-1))
pygame.display.update()
print('swaps: ',tick,' checks: ',checks)

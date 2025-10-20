import pygame,random,time

width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

def draw(tick):
    if tick%1 == 0:
        screen.fill((0,0,0))
        for a in range(len(listt)):
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,listt[a],1,800))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
    return tick+1

listt = []
for a in range(width):
    listt.append(random.randint(0,750))

def sortt(tick,fl,fr,checks):
    if fr-fl>-1:
        pivot = listt[fl]
        pivot_l = fl
        l = fl
        r = fr
        left = True
        while l<=r:
            if left:
                if pivot>listt[r]:
                    temp = listt[r]
                    listt[r] = pivot
                    listt[pivot_l] = temp
                    pivot_l =  r
                    left = False
                    tick = draw(tick)
                else:
                    r-=1
                checks+=1
            else:
                if pivot<listt[l]:
                    temp = listt[l]
                    listt[l] = pivot
                    listt[pivot_l] = temp
                    pivot_l =  l
                    left = True
                    tick = draw(tick)
                else:
                    l+=1
                checks+=1
            checks+=1
        if fl<width:
            tick,checks = sortt(tick,fl,pivot_l-1,checks)
            tick,checks = sortt(tick,pivot_l+1,fr,checks)
        checks+=1
    checks+=1
    return tick,checks
        






#listt.sort()
#listt.reverse()
tick = 0
checks = 0
count = width
start = time.time()
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    stuf = time.time()
    tick,checks = sortt(tick,0,len(listt)-1,checks)
    end_stuf = time.time()
    done = True

screen.fill((0,0,0))
end = time.time()
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('swaps: ',tick,' checks: ',checks,end-start)

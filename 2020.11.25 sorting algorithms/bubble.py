import pygame,random
width = int(input('Input the width '))
pygame.init()
screen = pygame.display.set_mode((width, 800))
clock = pygame.time.Clock()
done = False

listt = []
for a in range(width):
    listt.append(random.randint(0,750))
    
while not done:
    sort = 800
    tick = 0
    checks = 0
    while sort!=0:
        checks+=1
        sort = 0
        thing = 1
        for a in range(width-thing):
            if listt[a]>listt[a+1]:
                temp = listt[a]
                listt[a] = listt[a+1]
                listt[a+1] = temp
                sort+=1
            checks+=1
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
            if tick%100 == 0:
                screen.fill((0,0,0))
                for a in range(len(listt)):
                    pygame.draw.rect(screen,(255,0,0),pygame.Rect(a,800,1,listt[a]*-1))
                pygame.display.update()
            tick+=1
        thing==1
    done = True
for a in range(len(listt)):
    pygame.draw.rect(screen,(0,255,0),pygame.Rect(a,800,1,listt[a]*-1))
pygame.display.update()
print('bubble sort = swaps: ',tick,' checks: ',checks)

import pygame,math
pygame.init()
screen = pygame.display.set_mode((1200, 630))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def sortt(fl,fr,listt):
    if fr-fl>-1:
        pivot = listt[fl][1]
        pivot_l = fl
        l = fl
        r = fr
        left = True
        while l<=r:
            if left:
                if pivot>listt[r][1]:
                    temp = listt[r]
                    listt[r] = listt[pivot_l]
                    listt[pivot_l] = temp
                    pivot_l =  r
                    left = False
                else:
                    r-=1
            else:
                if pivot<listt[l][1]:
                    temp = listt[l]
                    listt[l] = listt[pivot_l]
                    listt[pivot_l] = temp
                    pivot_l =  l
                    left = True
                else:
                    l+=1
        if fl<21:
            listt = sortt(fl,pivot_l-1,listt)
            listt = sortt(pivot_l+1,fr,listt)
    return listt

times = [['Ja',0.765,0.839,0.838,0.790,0.776,0.691,0.708],
         ['Jb',0.686,0.655,0.628,0.664],
         ['T',0.840,0.841,0.904],
         ['F',1.228],
         ['Ra',0.927,1.045],
         ['Rb',1.408],
         ['Y',1.083,1.141,1.044],
         ['V',1.468],
         ['Na',1.681],
         ['Nb',2.082],
         ['Ua',0.638,0.763,0.673],
         ['Ub',0.685],
         ['H',0.904],
         ['Z',1.275],
         ['Aa',0.802],
         ['Ab',1.193],
         ['E',0.939],
         ['Ga',1.426],
         ['Gb',1.135,1.366],
         ['Gc',1.247],
         ['Gd',1.408,1.507]]

for y in range(len(times)):
    nlist = []
    for q in range(1,len(times[y])):
        nlist.append(times[y][q])
    nlist.sort()
    temp = times[y][0]
    times[y].clear()
    times[y].append(temp)
    for q in nlist:
        times[y].append(q)

times = sortt(0,len(times)-1,times)

    
    
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((255, 255, 255))
    for y in range(len(times)):
        write(50,y*30+15,(times[y][0]+' Perm'),(255,0,0),20)
        for a in range(1,len(times[y])):
            write(a*60+70,y*30+15,str(times[y][a]),(255,0,0),20)
        pygame.draw.line(screen,(255,0,0),(0,y*30+30),(1200,y*30+30),2)
    pygame.draw.line(screen,(255,0,0),(100,0),(100,630),2)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        

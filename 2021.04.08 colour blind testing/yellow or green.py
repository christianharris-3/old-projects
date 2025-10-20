import pygame,math,random
pygame.init()
screen = pygame.display.set_mode((750, 600))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

display = 0
data = []
tempcol = [random.randint(0,250),random.randint(100,250)]
clicking = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True            
    if display == 0:
        screen.fill((0,100,0))
        mpos = pygame.mouse.get_pos()
        pygame.draw.polygon(screen,(255,255,0),((500,0),(250,600),(750,600),(750,0)))
        pygame.draw.line(screen,(0,0,0),(500,0),(250,600),8)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,0,750,600),10)
        if pygame.Rect(250,400,250,75).collidepoint(mpos):
            pygame.draw.rect(screen,(150,150,0),pygame.Rect(250,400,250,75))
            if pygame.mouse.get_pressed()[0]:
                display =  1
        else:
            pygame.draw.rect(screen,(200,200,0),pygame.Rect(250,400,250,75))
        write(375,437,'PLAY',(0,0,0),60,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(250,400,250,75),7)
        write(200,250,'GREEN',(0,0,0),60,screen)
        write(550,250,'YELLOW',(0,0,0),60,screen)
    elif display == 1:
        screen.fill((tempcol[0],tempcol[1],0))
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,0,750,600),10)
        mpos = pygame.mouse.get_pos()
        mprs = pygame.mouse.get_pressed()
        ########
        if pygame.Rect(25,500,137,80).collidepoint(mpos):
            pygame.draw.rect(screen,(0,150,0),pygame.Rect(25,500,137,80))
            if mprs[0] and not clicking:
                data.append([tempcol,0])
                clicking = True
                tempcol = [random.randint(0,250),random.randint(100,250)]
        else:
            pygame.draw.rect(screen,(0,100,0),pygame.Rect(25,500,137,80))
        write(93,540,'GREEN',(0,0,0),40,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(25,500,137,80),7)
        ###########
        if pygame.Rect(212,500,137,80).collidepoint(mpos):
            pygame.draw.rect(screen,(250,250,0),pygame.Rect(212,500,137,80))
            if mprs[0] and not clicking:
                data.append([tempcol,1])
                clicking = True
                tempcol = [random.randint(0,250),random.randint(100,250)]
        else:
            pygame.draw.rect(screen,(200,200,0),pygame.Rect(212,500,137,80))
        write(281,540,'YELLOW',(0,0,0),40,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(212,500,137,80),7)
        #############
        if pygame.Rect(400,500,137,80).collidepoint(mpos):
            pygame.draw.rect(screen,(250,100,0),pygame.Rect(400,500,137,80))
            if mprs[0] and not clicking:
                data.append([tempcol,2])
                clicking = True
                tempcol = [random.randint(0,250),random.randint(100,250)]
        else:
            pygame.draw.rect(screen,(200,100,0),pygame.Rect(400,500,137,80))
        write(468,540,'ORANGE',(0,0,0),40,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(400,500,137,80),7)
        #############
        if pygame.Rect(587,500,137,80).collidepoint(mpos):
            pygame.draw.rect(screen,(0,0,255),pygame.Rect(587,500,137,80))
            if mprs[0] and not clicking:
                data.append([tempcol,3])
                clicking = True
                tempcol = [random.randint(0,250),random.randint(100,250)]
        else:
            pygame.draw.rect(screen,(0,0,200),pygame.Rect(587,500,137,80))
        write(656,540,'OTHER',(0,0,0),40,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(587,500,137,80),7)
        ############
        if pygame.Rect(525,25,200,80).collidepoint(mpos):
            pygame.draw.rect(screen,(255,255,255),pygame.Rect(525,25,200,80))
            if mprs[0] and not clicking:
                display = 2
                clicking = True
                print(data)
        else:
            pygame.draw.rect(screen,(200,200,200),pygame.Rect(525,25,200,80))
        write(625,65,'DONE',(0,0,0),60,screen)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(525,25,200,80),7)
        #############
        if not mprs[0]:
            clicking = False
        #print(clicking,data)
        write(50,40,str(len(data)),(0,0,0),60,screen)
    else:
        mpos = pygame.mouse.get_pos()
        screen.fill((255,255,255))
        for y in range(150):
            for x in range(250):
                pygame.draw.rect(screen,(x,y+100,0),pygame.Rect(x*3,y*3,3,3))
        for a in data:
            cols = [(0,100,0),(250,250,0),(250,100,0),(0,0,250)]
            pygame.draw.rect(screen,cols[a[1]],((a[0][0])*3,(a[0][1]-100)*3,9,9))
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,450,750,5))
        if mpos[1]<450:
            pygame.draw.rect(screen,(int(mpos[0]/3),int(mpos[1]/3)+100,0),pygame.Rect(0,455,750,145))


        
##        mpos = pygame.mouse.get_pos()
##        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,450,750,5))
##        if mpos[1]<450:
##            pygame.draw.rect(screen,(int(mpos[0]/3),int(mpos[1]/3)+100,0),pygame.Rect(0,455,750,145))
##            write(375,525,(str(int(mpos[0]/3))+','+str(int(mpos[1]/3)+100)+',0'),(0,0,0),50,screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()

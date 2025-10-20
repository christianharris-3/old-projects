import pygame,math,random,time
pygame.init()
screen = pygame.display.set_mode((800, 840))
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
def gen(width):
    array = []
    for y in range(24):
        array.append([])
        for x in range(round(width/10)):
            array[y].append(random.randint(0,1))
    array[11][0] = 0
    array[12][0] = 0
    return array

def check(ex,ey,array):
    if array[round((ey/40)-0.5)+2][round((ex/40)-0.5)]==1:
        return True
    else:
        return False
    
def iterate(bored):
    numbored = []
    for a in range(len(bored)):
        numbored.append([])
        for q in range(len(bored[a])):
            numbored[a].append(-1)

    for numy in range(1,len(bored)-1):
        for numx in range(1,len(bored[numy])-1):
            numbored[numy][numx]+=1
            if (bored[numy+1][numx-1])==1: numbored[numy][numx]+=1
            if (bored[numy+1][numx])==1: numbored[numy][numx]+=1
            if (bored[numy+1][numx+1])==1: numbored[numy][numx]+=1
            if (bored[numy][numx+1])==1: numbored[numy][numx]+=1
            if (bored[numy-1][numx+1])==1: numbored[numy][numx]+=1
            if (bored[numy-1][numx])==1: numbored[numy][numx]+=1
            if (bored[numy-1][numx-1])==1: numbored[numy][numx]+=1
            if (bored[numy][numx-1])==1: numbored[numy][numx]+=1
    for numy in range(len(bored)):
        for numx in range(len(bored[numy])):
            if numbored[numy][numx] == -1:
                numbored[numy][numx] = 3

    for numy in range(len(bored)):
        for numx in range(len(bored[numy])):
            if numbored[numy][numx]>4:
                bored[numy][numx]=0
            if numbored[numy][numx]<2:
                bored[numy][numx]=0
            if numbored[numy][numx]==3 or numbored[numy][numx]==4:
                bored[numy][numx]=1
            if numbored[numy][numx]==2 and bored[numy][numx]==1:
                bored[numy][numx]=1
            if numbored[numy][numx]!=3 and numbored[numy][numx]!=4 and bored[numy][numx]==0:
                bored[numy][numx]=0
    bored[11][0] = 0
    bored[12][0] = 0
    return bored

def game(level):
    done = False
    width = 600+level*200
    array = gen(width)
    x = 10
    y = 400
    ex = 10
    ey = 400
    scroll = 0
    tick = 0
    end_game = False
    if level<10:
        iterat = 220-level*20
    else:
        iterat = 5
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True                
        screen.fill((0, 0, 0))
        for yt in range(len(array)):
            for xt in range(len(array[yt])):
                if array[yt][xt] == 1:
                    pygame.draw.rect(screen,(200,0,0),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
                elif array[yt][xt] == 0:
                    pygame.draw.rect(screen,(0,100,0),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
                else:
                    pygame.draw.rect(screen,(0,0,100),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
        pre = pygame.key.get_pressed()
        if pre[pygame.K_UP]:
            ey-=5
            if check(ex,ey,array):
                ey+=5
        if pre[pygame.K_DOWN]:
            ey+=5
            if check(ex,ey,array):
                ey-=5
        if pre[pygame.K_LEFT]:
            ex-=5
            if check(ex,ey,array):
                ex+=5
        if pre[pygame.K_RIGHT]:
            ex+=5
            if check(ex,ey,array):
                ex-=5
        if ex>width:
            ex = width
        elif ex<0:
            ex = 0
        if ey>800:
            ey = 800
        if ey<0:
            ey = 0
                
        if pygame.mouse.get_pressed()[0]:
            mx = pygame.mouse.get_pos()
            ex+=(mx[0]-x)/50
            if check(ex,ey,array):
                ex-=(mx[0]-x)/50
            ey+=(mx[1]-y)/50
            if check(ex,ey,array):
                ey-=(mx[1]-x)/50
        tx = 0
        if ex>=400:
            tx=400
            if ex>width-400:
                tx = ex-(width-800)
        else:
            tx = ex

        x = round(tx)
        y = round(ey)
        scroll = round(ex-x)
        pygame.draw.circle(screen,(0,0,255),(x,y),5)
        tick+=1
        if tick%iterat == 0:
            tick = 0
            array = iterate(array)
            if check(ex,ey,array):
                end_game = True
                done = True
        if ex>width-20:
            done = True

        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,800,800,40))
        pygame.draw.rect(screen,(255,255,255),pygame.Rect(2,802,(iterat-tick)*3,34))
        write(740,820,('Level: '+str(level)),(255,255,255),30)
        pygame.display.flip()
        clock.tick(60)
    for yt in range(len(array)):
        for xt in range(len(array[yt])):
            if array[yt][xt] == 1:
                pygame.draw.rect(screen,(200,0,0),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
            elif array[yt][xt] == 0:
                pygame.draw.rect(screen,(0,100,0),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
            else:
                pygame.draw.rect(screen,(0,0,100),pygame.Rect(xt*40-scroll+1,yt*40+1-80,38,38))
    pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,800,800,40))
    pygame.draw.rect(screen,(255,255,255),pygame.Rect(2,802,(iterat-(tick*(level^2)))*3,34))
    pygame.draw.circle(screen,(0,0,255),(x,y),5)
    write(740,820,('Level: '+str(level)),(255,255,255),30)
    pygame.display.update()
    time.sleep(0.2)
    return level+1,end_game


while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True   
    screen.fill((255,100,0))
    pygame.draw.rect(screen,(50,100,150),pygame.Rect(50,50,700,740))
    mx = pygame.mouse.get_pos()
    if mx[0]>50 and mx[0]<750 and mx[1]>50 and mx[1]<790:
        pygame.draw.rect(screen,(50,100,200),pygame.Rect(50,50,700,740))
        if pygame.mouse.get_pressed()[0]:
            level = 1
            while 1:
                level,end_game = game(level)
                if end_game:
                    write(400,400,'GAME OVER',(255,255,255),100)
                    pygame.display.update()
                    time.sleep(1)
                    break
    write(400,420,'PLAY',(100,50,50),200)
    pygame.display.flip()

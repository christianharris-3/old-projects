import pygame,random,math,time
pygame.init()
screen = pygame.display.set_mode((560, 670))
clock = pygame.time.Clock()
pacmenr = [pygame.image.load('pacman1.png').convert(),pygame.image.load('pacman2.png').convert(),pygame.image.load('pacman3.png').convert(),pygame.image.load('pacman4.png').convert()]
for a in pacmenr:
    a.set_colorkey((255,255,255))

pacmenu = []
pacmenl = []
pacmend = []
for a in pacmenr:
    pacmenu.append(pygame.transform.rotate(a,90))
for a in pacmenr:
    pacmenl.append(pygame.transform.rotate(a,180))
for a in pacmenr:
    pacmend.append(pygame.transform.rotate(a,270))

def text_objects(text, font,col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(loc,text,s,col):
    largeText = pygame.font.Font('freesansbold.ttf',s)
    TextSurf, TextRect = text_objects(text, largeText,col)
    TextRect.center = loc
    screen.blit(TextSurf, TextRect)

    
class dot:
    def __init__(self,x,y,dot):
        self.x = x
        self.y = y
        self.dots = dot
    def draw(self):
        pygame.draw.circle(screen,(255,255,255),(self.x*20+10,self.y*20+10),self.dots)

class ghost:
    def __init__(self,target,y):
        self.t = target
        self.target = [280,240]
        self.x = 280
        self.y = y
        self.place = (290,310)
        self.r = 'u'
        self.ai = 'norm'
        self.timer = time.time()
    def draw(self,ghostrun):
        if time.time()-ghostrun>5:
            if self.t == [0,0]:
                pygame.draw.circle(screen,(0,0,200),(self.x+10,self.y+10),10)
            elif self.t == [0,1]:
                pygame.draw.circle(screen,(0,200,0),(self.x+10,self.y+10),10)
            elif self.t == [1,0]:
                pygame.draw.circle(screen,(0,200,200),(self.x+10,self.y+10),10)
            elif self.t == [1,1]:
                pygame.draw.circle(screen,(100,0,200),(self.x+10,self.y+10),10)
        else:
            pygame.draw.circle(screen,(100,100,100),(self.x+10,self.y+10),10)
    def movetoplace(self,ghostrun,grid):
        if self.x%20 == 0 and self.y%20 ==0:
            pospos = []
            if self.r == 'u':
                try:
                    if grid[int(self.y/20)-1][int(self.y/20)]==0:
                        pospos.append('u')
                except:
                    #pygame.draw.circle(screen,(255,255,255),(self.x,self.y),20)
                    print(self.x,self.y)
                if grid[int(self.y/20)][int(self.x/20)-1]==0:
                    pospos.append('l')
                if grid[int(self.y/20)][int(self.x/20)+1]==0:
                    pospos.append('r')
            elif self.r == 'r':
                if grid[int(self.y/20)][int(self.x/20)+1]==0:
                    pospos.append('r')
                if grid[int(self.y/20)-1][int(self.x/20)]==0:
                    pospos.append('u')
                if grid[int(self.y/20)+1][int(self.x/20)]==0:
                    pospos.append('d')
            elif self.r == 'd':
                if grid[int(self.y/20)+1][int(self.x/20)]==0:
                    pospos.append('d')
                if grid[int(self.y/20)][int(self.x/20)-1]==0:
                    pospos.append('l')
                if grid[int(self.y/20)][int(self.x/20)+1]==0:
                    pospos.append('r')
            elif self.r == 'l':
                if grid[int(self.y/20)][int(self.x/20)-1]==0:
                    pospos.append('l')
                if grid[int(self.y/20)-1][int(self.x/20)]==0:
                    pospos.append('u')
                if grid[int(self.y/20)+1][int(self.x/20)]==0:
                    pospos.append('d')
            if time.time()-ghostrun>5:
                if len(pospos) != 1 and pospos != []:
                    pospospos = []
                    for a in pospos:
                        if a == 'r':
                            pospospos.append([abs((self.target[0]-(self.x+20))**2)+abs((self.target[1]-self.y)**2),'r'])
                        elif a == 'd':
                            pospospos.append([abs((self.target[0]-self.x)**2)+abs((self.target[1]-(self.y+20))**2),'d'])
                        elif a == 'l':
                            pospospos.append([abs((self.target[0]-(self.x-20))**2)+abs((self.target[1]-self.y)**2),'l'])
                        elif a == 'u':
                            pospospos.append([abs((self.target[0]-self.x)**2)+abs((self.target[1]-(self.y-20))**2),'u'])
                    mint = pospospos[0][0]
                    thing = pospospos[0][1]
                    for a in range(len(pospospos)):
                        if mint>pospospos[a][0]:
                            mint = pospospos[a][0]
                            thing = pospospos[a][1]
                    self.r = thing
                elif len(pospos) != 0:
                    self.r = pospos[0]
            else:
                if len(pospos) != 1 and pospos != []:
                    self.r = pospos[random.randint(0,len(pospos)-1)]
                elif pospos != []:
                    self.r = pospos[0]
        if time.time()-ghostrun>5:
            if self.y%2 == 1:
                self.y+=1
            elif self.x%2 == 1:
                self.x+=1
            if self.r == 'u': self.y-=2
            elif self.r == 'd': self.y+=2
            elif self.r == 'l': self.x-=2
            elif self.r == 'r': self.x+=2
        else:
            if self.r == 'u': self.y-=1
            elif self.r == 'd': self.y+=1
            elif self.r == 'l': self.x-=1
            elif self.r == 'r': self.x+=1
        if self.x < 1:
            self.x = 540
            self.r = 'l'
        elif self.x > 539:
            self.x = 0
            self.r = 'r'

    def set_target(self,playerx,playery,grid):
        if self.ai == 'norm':
            if time.time()-self.timer<1:
                self.target = [280,200]
            elif round(time.time()-self.timer)%20<10:
                grid[12][14] = 1
                grid[12][13] = 1
                newtarget = []
                newtarget.append(self.t[0]*560)
                newtarget.append(self.t[1]*620)
                self.target = newtarget
            else:
                newtarget = []
                newtarget.append(playerx*2)
                newtarget.append(playery*2)
                self.target = newtarget
        elif self.ai == 'run':
            pass
def makedots():
    g = [[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
        [1,4,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,4,1],
        [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
        [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
        [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
        [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
        [1,1,1,1,1,1,0,1,1,1,1,1,2,1,1,2,1,1,1,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,1,1,1,2,1,1,2,1,1,1,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,2,2,2,2,2,2,2,2,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,1,1,1,2,2,1,1,1,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,1,2,2,2,2,2,2,1,2,1,1,0,1,1,1,1,1,1],
        [2,2,2,2,2,2,0,2,2,2,1,2,2,2,2,2,2,1,2,2,2,0,2,2,2,2,2,2],
        [1,1,1,1,1,1,0,1,1,2,1,2,2,2,2,2,2,1,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,2,2,2,2,2,2,2,2,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
        [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
        [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
        [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
        [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
        [1,4,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,4,1],
        [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
        [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
        [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
        [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
        [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
        [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]]
    #print(len(g),len(g[1]))
    dots = []
    for y in range(30):
        for x in range(27):
            if g[y][x] == 0:
                dots.append(dot(x,y,3))
            elif g[y][x] == 4:
                dots.append(dot(x,y,5))
    return dots

def life(dots,score):
    grid = [[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
            [1,4,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,4,1],
            [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
            [1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,0,1,1,1,1,1,2,1,1,2,1,1,1,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,1,1,1,2,1,1,2,1,1,1,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,2,2,2,2,2,2,2,2,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,1,1,1,2,2,1,1,1,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,1,2,2,2,2,2,2,1,2,1,1,0,1,1,1,1,1,1],
            [2,2,2,2,2,2,0,2,2,2,1,2,2,2,2,2,2,1,2,2,2,0,2,2,2,2,2,2],
            [1,1,1,1,1,1,0,1,1,2,1,2,2,2,2,2,2,1,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,2,2,2,2,2,2,2,2,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
            [1,1,1,1,1,1,0,1,1,2,1,1,1,1,1,1,1,1,2,1,1,0,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
            [1,0,1,1,1,1,0,1,1,1,1,1,0,1,1,0,1,1,1,1,1,0,1,1,1,1,0,1],
            [1,4,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,4,1],
            [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
            [1,1,1,0,1,1,0,1,1,0,1,1,1,1,1,1,1,1,0,1,1,0,1,1,0,1,1,1],
            [1,0,0,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,0,0,1],
            [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
            [1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]]
    ngrid = []
    for y in grid:
        ngrid.append([])
        for x in y:
            if x != 2:
                ngrid[-1].append(x)
            else:
                ngrid[-1].append(0)
    grid = ngrid
    playerx = 135
    playery = 230
    direction = 'n'
    pdirection = 'r'
    ghosts = [ghost([0,0],300),ghost([0,1],300),ghost([1,0],300),ghost([1,1],300)]
    ghostrun = time.time()-10
    flicker = 0
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,0,560,620))
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(400,0,560,670))
        for a in dots:
            a.draw()
        pygame.draw.rect(screen,(20,20,20),pygame.Rect(0,0,560,620),18)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(0,284,25,13),18)
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(540,284,25,13),18)
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if (grid[y][x]==1 and grid[y][x-1]==1):
                    pygame.draw.line(screen,(20,20,20),(x*20+10,y*20+10),(x*20-10,y*20+10),10)
                if (grid[y][x]==1 and grid[y-1][x]==1):
                    pygame.draw.line(screen,(20,20,20),(x*20+10,y*20+10),(x*20+10,y*20-10),10)
                try:
                    if (grid[y][x]==1 and grid[y+1][x]==1 and grid[y+1][x+1]==1 and grid[y][x+1]==1):
                        pygame.draw.rect(screen,(20,20,20),pygame.Rect(x*20+15,y*20+15,15,15))
                except:
                    pass

        for a in ghosts:
            a.draw(ghostrun)
            a.set_target(playerx,playery,grid)
            a.movetoplace(ghostrun,grid)
            
        if direction == 'n':
            pressed = pygame.key.get_pressed()
            if pressed[pygame.K_LEFT]:
                if playerx>10:
                    if grid[int(playery/10)][int(playerx/10-1)] != 1:
                        direction = 'l'
                if playery==140 and playerx==10:
                    playerx=270
            if pressed[pygame.K_RIGHT]:
                if playerx<260:
                    if grid[int(playery/10)][int(playerx/10+1)] != 1:
                        direction = 'r'
                if playery==140 and playerx==260:
                    playerx=0
            if pressed[pygame.K_UP] and playery>10:
                if grid[int(playery/10-1)][int(playerx/10)] != 1:
                    direction = 'u'
            if pressed[pygame.K_DOWN] and playery<290:
                if grid[int(playery/10+1)][int(playerx/10)] != 1:
                    direction = 'd'
        if direction == 'l':
            playerx-=1
            
        if direction == 'r':
            playerx+=1
        if direction == 'u':
            playery-=1
        if direction == 'd':
            playery+=1
        if playerx%10==0 and playery%10==0:
            direction = 'n'
            for a in dots:
                if a.x*10 == playerx and a.y*10 == playery:
                    if a.dots == 5:
                        ghostrun = time.time()
                    dots.remove(a)
                    score+=10
                    break
        if time.time()-ghostrun>5:
            for a in ghosts:
                if playerx*2>a.x-5 and playerx*2<a.x+5 and playery*2>a.y-5 and playery*2<a.y+5:
                    done = True
        else:
            for a in ghosts:
                if playerx*2>a.x-5 and playerx*2<a.x+5 and playery*2>a.y-5 and playery*2<a.y+5:
                    thing = a.t
                    ghosts.remove(a)
                    ghosts.append(ghost(thing,240))
                    score+=100
        if direction != 'n':
            pdirection = direction
        if direction != 'n':
            flicker +=1
            if direction == 'r': itype = pacmenr
            elif direction == 'u': itype = pacmenu
            elif direction == 'l': itype = pacmenl
            elif direction == 'd': itype = pacmend
            if flicker<5:
                screen.blit(itype[0],(playerx*2,playery*2))
            elif flicker<10:
                screen.blit(itype[1],(playerx*2,playery*2))
            elif flicker<15:
                screen.blit(itype[2],(playerx*2,playery*2))
            elif flicker<20:
                screen.blit(itype[3],(playerx*2,playery*2))
            elif flicker<25:
                screen.blit(itype[2],(playerx*2,playery*2))
            elif flicker<30:
                screen.blit(itype[1],(playerx*2,playery*2))
            elif flicker<35:
                flicker = 0
                screen.blit(itype[0],(playerx*2,playery*2))
        else:
            if pdirection == 'r': itype = pacmenr
            elif pdirection == 'u': itype = pacmenu
            elif pdirection == 'l': itype = pacmenl
            elif pdirection == 'd': itype = pacmend
            screen.blit(itype[2],(playerx*2,playery*2))
        if len(dots) == 0:
            time.sleep(1)
            dots = makedots()
            score+=1000
        write((500,650),str(score),30,(255,255,255))
        pygame.display.update()
        clock.tick(100)
    time.sleep(1)
    return dots,score

score = 0
screen.blit(pacmenr[1],(15,640))
screen.blit(pacmenr[1],(45,640))
screen.blit(pacmenr[1],(75,640))
dots,score = life(makedots(),score)
pygame.draw.rect(screen,(0,0,0),pygame.Rect(75,640,20,20))
dots,score = life(dots,score)
pygame.draw.rect(screen,(0,0,0),pygame.Rect(45,640,20,20))
dots,score = life(dots,score)
pygame.draw.rect(screen,(0,0,0),pygame.Rect(15,640,20,20))
write((280,300),'GAME OVER',50,(255,0,0))
pygame.display.update()

import pygame,random,math,time

pygame.init()
screen = pygame.display.set_mode((1450,700))
clock = pygame.time.Clock()

def text_objects(text, font,t):
    if t == 0:
        textSurface = font.render(text, True, (0,0,255))
    else:
        textSurface = font.render(text, True, (50,200,200))
    return textSurface, textSurface.get_rect()

def write(x,y,text,t):
    if t == 0:
        largeText = pygame.font.Font('freesansbold.ttf',100)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',30)
    TextSurf, TextRect = text_objects(text, largeText,t)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class screenc:
    def __init__(self,screenv,tempgrid):
        self.screenv = screenv
        self.lifes = 3
        self.x = 325
        self.y = 675
        self.extrax = self.x
        self.extray = self.y
        self.r = 0
        self.reload = 0
        self.reload2 = 0
        self.reloadtime = time.time()
        self.grid = []
        if tempgrid == 0:
            for y in range(14):
                self.grid.append([])
                for x in range(14):
                    if random.randint(1,6) == 1 and not(((x==6 or x==7) and (y==13 or y==0))):
                        self.grid[y].append(1)
                    else:
                        self.grid[y].append(0)
        else:
            temscreen = []
            for a in tempgrid:
                i = []
                for s in a:
                    i.insert(0,s)
                temscreen.insert(0,i)
            self.grid = temscreen
    def draw(self,otherscreen):
        for i in range(len(self.grid)):
            for a in range(len(self.grid[i])):
                if self.grid[i][a]:
                    pygame.draw.rect(screen,(100,100,100),pygame.Rect(self.screenv+a*50,i*50,50,50))
        self.extrax = round(self.x)
        self.extray = round(self.y)
        pygame.draw.line(screen,(0,200,0),(self.extrax+self.screenv,self.extray),(self.extrax+self.screenv-math.sin((self.r*math.pi)/180)*30,self.extray-math.cos((self.r*math.pi)/180)*30),4)
        pygame.draw.line(screen,(200,0,0),(700-otherscreen.extrax+self.screenv,700-otherscreen.extray),(700-(otherscreen.extrax-math.sin((otherscreen.r*math.pi)/180)*30)+self.screenv,700-(otherscreen.extray-math.cos((otherscreen.r*math.pi)/180)*30)),4)
    def drawb(self,otherscreen):
        pygame.draw.rect(screen,(0,100,0),pygame.Rect(self.screenv,0,700,700))
        pygame.draw.circle(screen,(0,200,0),(self.extrax+self.screenv,self.extray),20)
        pygame.draw.circle(screen,(200,0,0),(700-otherscreen.extrax+self.screenv,700-otherscreen.extray),20)
    def move(self,buls):
        pressed = pygame.key.get_pressed()
        mx = math.sin((self.r*math.pi)/180)*2
        my = math.cos((self.r*math.pi)/180)*2
        self.reload+=1
        if self.reload2>3:
            self.reloadtime = time.time()
            self.reload2 = 0
        if self.screenv != 0:
            if pressed[pygame.K_LEFT] and self.x>20:
                self.r+=2
            if pressed[pygame.K_RIGHT] and self.x<680:
                self.r-=2
            if pressed[pygame.K_UP] and self.y>20 and self.x<680 and self.x>20 and self.y<680:
                self.y-=my
                if self.checky():
                    self.y+=my
                self.x-=mx
                if self.checkx():
                    self.x+=mx
            if pressed[pygame.K_DOWN] and self.y>20 and self.x<680 and self.x>20 and self.y<680:
                self.y+=my
                if self.checky():
                    self.y-=my
                self.x+=mx
                if self.checkx():
                    self.x-=mx
            if pressed[pygame.K_RSHIFT] and self.reload>25 and time.time()-self.reloadtime>1.5:
                self.reload2+=1
                self.reload = 0
                buls.append(bullet(self.x+self.screenv,self.y,self.r,0))
        else:
            if pressed[pygame.K_a]:
                self.r+=2
            if pressed[pygame.K_d]:
                self.r-=2
            if pressed[pygame.K_w] and self.y>20 and self.x<680 and self.x>20 and self.y<680:
                self.y-=my
                if self.checky():
                    self.y+=my
                self.x-=mx
                if self.checkx():
                    self.x+=mx
            if pressed[pygame.K_s] and self.y>20 and self.x<680 and self.x>20 and self.y<680:
                self.y+=my
                if self.checky():
                    self.y-=my
                self.x+=mx
                if self.checkx():
                    self.x-=mx
            if pressed[pygame.K_SPACE] and self.reload>25 and time.time()-self.reloadtime>1.5:
                self.reload2+=1
                self.reload = 0
                buls.append(bullet(self.x+self.screenv,self.y,self.r,1))
        return buls                    
    def checkx(self):
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if (self.grid[y][x] and self.x<x*50+70 and self.x>x*50-20 and self.y>y*50-20 and self.y<y*50+70) or self.x>680 or self.x<20:
                    return True
        return False
    def checky(self):
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if (self.grid[y][x] and self.y>y*50-20 and self.y<y*50+70 and self.x<x*50+70 and self.x>x*50-20) or self.y<20 or self.y>680:
                    return True
        return False
class bullet:
    def __init__(self,x,y,r,t):
        self.r = r
        self.x = x
        self.y = y
        self.t = t
    def move(self):
        self.x -= (math.sin((self.r*math.pi)/180))*10
        self.y -= (math.cos((self.r*math.pi)/180))*10
        pygame.draw.line(screen,(255,255,255),(self.x-(math.sin((self.r*math.pi)/180)*10),self.y-(math.cos((self.r*math.pi)/180)*10)),(self.x,self.y),2)
        pygame.draw.line(screen,(255,255,255),(700-(self.x-math.sin(((360-self.r)*math.pi)/180)*10)+750,700-self.y-(math.cos(((360-self.r)*math.pi)/180)*10)),(700-self.x+750,700-self.y),2)

def code(ls,rs):        
    screen1 = screenc(0,0)
    screen2 = screenc(750,screen1.grid)
    buls = []
    done = False
    lhit = 10
    rhit = 10
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen1.drawb(screen2)
        screen2.drawb(screen1)
        for a in buls:  
            a.move()
        screen1.draw(screen2)
        screen2.draw(screen1)
        buls = screen1.move(buls)
        buls = screen2.move(buls)
        for a in buls:
            if a.t:
                if a.x<0 or a.x>700 or a.y<0 or a.y>700:
                    buls.remove(a)
                else:
                    for y in range(len(screen1.grid)):
                        for x in range(len(screen1.grid[y])):
                            if screen1.grid[y][x] and a.x<x*50+50 and a.x>x*50 and a.y>y*50 and a.y<y*50+51:
                                try:
                                    buls.remove(a)
                                except:
                                    pass
                if a in buls:
                    if a.x>700-screen2.x-20 and a.x<700-screen2.x+20 and a.y>700-screen2.y-20 and a.y<700-screen2.y+20:
                        pygame.draw.rect(screen,(255,0,0),pygame.Rect(750,0,700,700))
                        rhit = 0
                        screen1.lifes-=1
                        buls.remove(a)
                        if screen1.lifes==0:
                            done = True
                            win = 'left'
                        else:
                            break
            else:
                if a.x<750 or a.x>1450 or a.y<0 or a.y>700:
                    buls.remove(a)
                else:
                    for y in range(len(screen2.grid)):
                        for x in range(len(screen2.grid[y])):
                            if screen2.grid[y][x] and a.x<x*50+800 and a.x>x*50+750 and a.y>y*50 and a.y<y*50+50:
                                try:
                                    buls.remove(a)
                                except:
                                    pass
                if a in buls:
                    if a.x-750>700-screen1.x-20 and a.x-750<700-screen1.x+20 and a.y>700-screen1.y-20 and a.y<700-screen1.y+20:
                        pygame.draw.rect(screen,(255,0,0),pygame.Rect(0,0,700,700))
                        lhit = 0
                        screen2.lifes-=1
                        buls.remove(a)
                        if screen2.lifes==0:
                            done = True
                            win = 'right'
                        else:
                            break
        lhit+=1
        rhit+=1
        if lhit<10:
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(0,0,700,700))
        if rhit<10:
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(750,0,700,700))
        pygame.draw.rect(screen,(0,0,0),pygame.Rect(700,0,50,700))
        write(725,350,(str(ls)+':'+str(rs)),1)
        pygame.display.update()
        clock.tick(100)
    return win
        
ls,rs = 0,0
while 1:
    won = code(ls,rs)
    if won=='left':
        write(350,350,'YOU WIN',0)
        write(1100,350,'YOU LOSE',0)
        ls+=1
    else:
        write(1100,350,'YOU WIN',0)
        write(350,350,'YOU LOSE',0)
        rs+=1
    pygame.display.flip()
    time.sleep(3)

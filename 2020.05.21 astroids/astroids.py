import pygame, math, random, time

pygame.init()
screen = pygame.display.set_mode((800, 800))

def text_objects(text, font):
    textSurface = font.render(text, True, (0,255,100))
    return textSurface, textSurface.get_rect()

def write(x,y,text,style):
    if style == 0:
        largeText = pygame.font.Font('freesansbold.ttf',100)
    elif style == 1:
        largeText = pygame.font.Font('freesansbold.ttf',50)
    TextSurf, TextRect = text_objects(text, largeText)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class bullet:
    def __init__(self,x,y,dir,num):
        self.x = x
        self.y = y
        self.prex = x
        self.prey = y
        self.dir = dir
        self.num = num
    def move(self):
        self.prex = self.x
        self.prey = self.y
        self.x += math.sin((self.dir*math.pi)/180)*10
        self.y += math.cos((self.dir*math.pi)/180)*10
    def draw(self):
        pygame.draw.line(screen, (255,255,255), (self.x,self.y),(self.prex,self.prey), 3)
    def check(self, bul):
        rand = random.randint(0,5)
        if rand>6:
            if self.x>800:
                if len(bul)>self.num:
                    del bul[self.num]
            if self.x<0:
                if len(bul)>self.num:
                    del bul[self.num]
            if self.y>800:
                if len(bul)>self.num:
                    del bul[self.num]
            if self.y<0:
                if len(bul)>self.num:
                    del bul[self.num]
        else:
            if self.x>800: self.x=0
            if self.x<0: self.x=800
            if self.y>800: self.y=0
            if self.y<0: self.y=800
            
class rock:
    def __init__(self,x,y,dire,size,num):
        self.x = x
        self.y = y
        self.size = size
        self.dire = dire
        self.num = num
        
    def moaw(self,roc_speed):
        self.y += math.cos((self.dire*math.pi)/180.0)*((110-self.size)/10)*roc_speed
        self.x += math.sin((self.dire*math.pi)/180.0)*((110-self.size)/10)*roc_speed
        pygame.draw.circle(screen, (150,150,150), (round(self.x), round(self.y)), self.size)

    def check(self):
        if self.x>800: self.x=0
        if self.x<0: self.x=800
        if self.y>800: self.y=0
        if self.y<0: self.y=800
        
    def bullet_check(self,buls,roc,score):
        try:
            for k in range(len(buls)-1):
                if self.x-self.size/2<buls[k].x:
                    if self.x+self.size/2>buls[k].x:
                        if self.y-self.size/2<buls[k].y:
                            if self.y+self.size/2>buls[k].y:
                                del buls[k]
                                del roc[self.num]
                                for q in range(2):
                                    if self.size>20:
                                        roc.append(rock(self.x,self.y,random.randint(-180,180) ,round(self.size/2),0))
                                score+=1
        except:
            pass
        return buls,roc,score
def code(stars):
    done = False
    x = 300
    y = 300
    xm = 0
    ym = 0
    r = 45
    speed = 4
    bul = []
    n=0    
    roc = []
    reload = 0
    roc_speed = 0.2
    for i in range(1):
        ro = rock(random.randint(0,1)*800,random.randint(0,800),random.randint(-180,180),random.randint(5,100),i)
        roc.append(ro)
    clock = pygame.time.Clock()
    score = 0
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True                

        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_DOWN]:
            if r>0:
                if r>90:
                    x -= math.sin((r*math.pi)/180)
                    y -= math.cos((r*math.pi)/180)
                elif r>0: 
                    x -= math.sin((r*math.pi)/180)
                    y -= math.cos((r*math.pi)/180)
            else:
                if r<-90:
                    x -= math.sin((r*math.pi)/180)
                    y -= math.cos((r*math.pi)/180)
                else:
                    x -= math.sin((r*math.pi)/180)
                    y -= math.cos((r*math.pi)/180)
        if pressed[pygame.K_UP]:
            if r>0:
                if r>90:
                    x += math.sin((r*math.pi)/180)*speed
                    y += math.cos((r*math.pi)/180)*speed
                elif r>0: 
                    x += math.sin((r*math.pi)/180)*speed
                    y += math.cos((r*math.pi)/180)*speed
            else:
                if r<-90:
                    x += math.sin((r*math.pi)/180)*speed
                    y += math.cos((r*math.pi)/180)*speed
                else:
                    x += math.sin((r*math.pi)/180)*speed
                    y += math.cos((r*math.pi)/180)*speed
        if ym>10:
            ym=10
        elif ym<-10:
            ym=-10
        if xm>10:
            xm=10
        elif xm<-10:
            xm=-10
            
        if ym>0.5:
            ym-=1
        elif ym<-0.1:
            ym+=0.1
        else:
            ym=0
        if xm>0.5:
            xm-=1
        elif xm<-0.1:
            xm+=0.1
        else:
            xm=0
        x+=xm
        y+=ym
                        
        if pressed[pygame.K_RIGHT]:
            r -= 3
            if r<-180:
                r = 180
        if pressed[pygame.K_LEFT]:
            r += 3
            if r>180:
                r = -180
        if pressed[pygame.K_SPACE] and reload>10:
            bull = bullet(x,y,r,n)
            n+=1
            bul.append(bull)
            reload = 0
        reload+=1
        screen.fill((0, 0, 0))
        for s in stars:
            pygame.draw.line(screen,(255,255,255),(s[0]-2,s[1]),(s[0]+2,s[1]),1)
            pygame.draw.line(screen,(255,255,255),(s[0],s[1]-2),(s[0],s[1]+2),1)
        for t in range (len(bul)):
            if len(bul)>t:
                bul[t].move()
                bul[t].draw()
                bul[t].check(bul)
                
        for v in range (len(bul)):
            bul[v].num = v
                             
        if x>800:
            x -= 800
        if x<0:
            x += 800
        if y>800:
            y -= 800
        if y<0:
            y += 800
            

        if r>0:
            if r>90:
                xd = 30*math.sin((r*math.pi)/180)
                yd = 30*math.cos((r*math.pi)/180)
            elif r>0: 
                xd = 30*math.sin((r*math.pi)/180)
                yd = 30*math.cos((r*math.pi)/180)
        else:
            if r<-90:
                xd = 30*math.sin((r*math.pi)/180)
                yd = 30*math.cos((r*math.pi)/180)
            else:
                xd = 30*math.sin((r*math.pi)/180)
                yd = 30*math.cos((r*math.pi)/180)
                
        if r>0:
            if r>90:
                xe = 30*math.sin(((r+90)*math.pi)/180)
                ye = 30*math.cos(((r+90)*math.pi)/180)
            elif r>0: 
                xe = 30*math.sin(((r+90)*math.pi)/180)
                ye = 30*math.cos(((r+90)*math.pi)/180)
        else:
            if r<-90:
                xe = 30*math.sin(((r+90)*math.pi)/180)
                ye = 30*math.cos(((r+90)*math.pi)/180)
            else:
                xe = 30*math.sin(((r+90)*math.pi)/180)
                ye = 30*math.cos(((r+90)*math.pi)/180)
                
        if random.randint(0,100)==69:
            ro = rock(random.randint(0,1)*800,random.randint(0,800),random.randint(-180,180),random.randint(5,100),i)
            roc.append(ro)
        
        h=0
        while h<len(roc):           
            roc[h].moaw(roc_speed)
            roc[h].check()
            if roc[h].x-roc[h].size/2<x and roc[h].x+roc[h].size/2>x and roc[h].y-roc[h].size/2<y and roc[h].y+roc[h].size/2>y:
                done = True
            bul,roc,score = roc[h].bullet_check(bul,roc,score)
            for i in range(len(roc)):
                roc[i].num = i
            h+=1
        write(400,50,str(score),0)
        pygame.draw.polygon(screen, (255,255,255), ((x-xe/3,y-ye/3),(x+xd,y+yd),(x+xe/3,y+ye/3)))
        
        pygame.display.flip()
        clock.tick(60)
        if roc_speed<1:
            roc_speed+=0.001
    return score

score = -1
stars = []
for s in range(100):
    star = [random.randint(0,800),random.randint(0,800)]
    stars.append(star)
while 1:
    go = False
    while not go:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((0,0,0))
        for s in stars:
            pygame.draw.line(screen,(255,255,255),(s[0]-2,s[1]),(s[0]+2,s[1]),1)
            pygame.draw.line(screen,(255,255,255),(s[0],s[1]-2),(s[0],s[1]+2),1)
        write(400,300,'Asteroids',0)
        pygame.draw.rect(screen, (100,100,0), pygame.Rect(300,370,200,60))
        write(400,400,'Play',1)
        if score != -1:
            write(400,500,'Your score was '+str(score),1)
        mx = pygame.mouse.get_pos()
        pre = pygame.mouse.get_pressed()
        if mx[0]>300 and mx[0]<500 and mx[1]>370 and mx[1]<430:
            pygame.draw.rect(screen, (150,150,0), pygame.Rect(300,370,200,60))
            write(400,400,'Play',1)
            if pre[0]:
                go = True
        pygame.display.flip()
        
    score = code(stars)
    print(score)

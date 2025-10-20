import pygame,time,random,math
pygame.init()
screenw = 800
screenh = 800
screen = pygame.display.set_mode((screenw,screenh))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (int(x),int(y))
    screen.blit(TextSurf, TextRect)

class REC:
    def __init__(self,x,y,w,h,scale,screenw,screenh,id):
        self.x = x
        self.y = y
        self.w = w*scale
        self.h = h*scale
        self.rect = pygame.Rect(self.x,self.y,self.w,self.h)
        self.screenw = screenw
        self.screenh = screenh
        self.scale = scale
        co = random.randint(70,150)
        self.col = (co,co,co)
        self.velocity = [random.random()*5,random.random()*math.pi*2]
        self.prepforce = [0,0]
        self.bouncefriction = 1.5
        self.airres = 0.9999
        self.density = 1
        self.id = id
        self.mass = w*h*self.density
        self.selected = False
    def applyforce(self,scale,direc,vector):
        C = (math.pi-(vector[1]-direc))
        C = abs(C%(math.pi*2))
        b = scale
        a = vector[0]
        c = math.sqrt(a**2+b**2-2*a*b*math.cos(C))
        if c == 0: c = 0.0000000001
        if a == 0: a = 0.0000000001
        if (a**2+c**2-b**2)/(2*a*c)>1:
            B = math.acos(1)
        elif (a**2+c**2-b**2)/(2*a*c)<-1:
            B = math.cos(-1)
        else:
            B = math.acos((a**2+c**2-b**2)/(2*a*c))
        vector[0] = c
        if C>math.pi:
            vector[1] += B
        if C<math.pi:
            vector[1] -= B
        
        return vector
    def draw(self,scale,forcelinered):
        if self.selected: pygame.draw.rect(screen,(0,0,0),pygame.Rect(self.x-2,self.y-2,self.w+4,self.h+4))
        pygame.draw.rect(screen,self.col,pygame.Rect(self.x,self.y,self.w,self.h))
        if False:
            pygame.draw.line(screen,(255,0,0),(self.x+self.w/2,self.y+self.h/2),(self.x+self.w/2+(self.x-self.prevcords[0])*60/forcelinered,self.y+self.h/2+(self.y-self.prevcords[1])*60/forcelinered),3)
        #pygame.draw.line(screen,(0,255,0),(self.x+self.w/2,self.y+self.h/2),(self.x+self.w/2+self.prepforce[0]*math.cos(self.prepforce[1]),self.y+self.h/2+self.prepforce[0]*math.sin(self.prepforce[1])),3)
        
    def move(self,scale):
        self.prevcords = [self.x,self.y]
        self.velocity = self.applyforce(9.81/60,math.pi/2,self.velocity)
        self.velocity[0]*=self.airres**(self.velocity[0])
        self.x+=self.velocity[0]*math.cos(self.velocity[1])/60*scale
        self.y+=self.velocity[0]*math.sin(self.velocity[1])/60*scale
        self.wallbounce()
        self.rect = pygame.Rect(self.x,self.y,self.w,self.h)
    def rectbounce(self,otherrect):
        sxcomp = self.velocity[0]*math.cos(self.velocity[1])
        sycomp = self.velocity[0]*math.sin(self.velocity[1])
        oxcomp = otherrect.velocity[0]*math.cos(otherrect.velocity[1])
        oycomp = otherrect.velocity[0]*math.sin(otherrect.velocity[1])
        
        sxvel = (sxcomp*self.mass+oxcomp*otherrect.mass)*(self.mass/(self.mass+otherrect.mass))
        syvel = (sycomp*self.mass+oycomp*otherrect.mass)*(self.mass/(self.mass+otherrect.mass))
        oxvel = (sxcomp*self.mass+oxcomp*otherrect.mass)*(otherrect.mass/(self.mass+otherrect.mass))
        oyvel = (sycomp*self.mass+oycomp*otherrect.mass)*(otherrect.mass/(self.mass+otherrect.mass))

##        angle = math.atan((syvel)/(sxvel))
##        if sxvel<0: angle+=math.pi
##        otherrect.velocity = [math.sqrt((syvel)**2+(sxvel)**2),angle]
##
##        angle = math.atan((oyvel)/(oxvel))
##        if oxvel<0: angle+=math.pi
##        self.velocity = [math.sqrt((oyvel)**2+(oxvel)**2),angle]
##        
        if self.x<otherrect.x:
            xoff = otherrect.x-(self.x+self.w)
        else:
            xoff = otherrect.x+otherrect.w-self.x
        if self.y<otherrect.y:
            yoff = otherrect.y-(self.y+self.h)
        else:
            yoff = otherrect.y+otherrect.h-self.y
        if abs(xoff)<abs(yoff):
            self.x+=xoff
        else:
            self.y+=yoff

        moved = False
        if self.y+self.h>screenh:
            self.y = screenh-self.h
            moved = True
        elif self.y<0:
            self.y = 0
            moved = True
        if self.x+self.w>screenw:
            self.x = screenw-self.w
            moved = True
        elif self.x<0:
            self.x = 0
            moved = True
            
        if otherrect.y+otherrect.h>screenh:
            otherrect.y = screenh-otherrect.h
            moved = True
        elif otherrect.y<0:
            otherrect.y = 0
            moved = True
        if otherrect.x+otherrect.w>screenw:
            otherrect.x = screenw-otherrect.w
            moved = True
        elif otherrect.x<0:
            otherrect.x = 0
            moved = True
        if moved:
            if otherrect.x<self.x:
                xoff = self.x-(otherrect.x+otherrect.w)
            else:
                xoff = self.x+self.w-otherrect.x
            if otherrect.y<self.y:
                yoff = self.y-(otherrect.y+otherrect.h)
            else:
                yoff = self.y+self.h-otherrect.y
            if abs(xoff)<abs(yoff):
                otherrect.x+=xoff
            else:
                otherrect.y+=yoff
            
    def wallbounce(self):
        xcomp = self.velocity[0]*math.cos(self.velocity[1])
        ycomp = self.velocity[0]*math.sin(self.velocity[1])
        prepforce = [0,0]
        if self.y+self.h>screenh:
            self.y = screenh-self.h
            prepforce = self.applyforce(ycomp*self.bouncefriction,math.pi*1.5,prepforce)
        elif self.y<0:
            self.y = 0
            prepforce = self.applyforce(ycomp*self.bouncefriction,math.pi/2,prepforce)
        if self.x+self.w>screenw:
            self.x = screenw-self.w
            prepforce = self.applyforce(xcomp*self.bouncefriction,math.pi,prepforce)
            prepforce[1]=math.pi
        elif self.x<0:
            self.x = 0
            prepforce = self.applyforce(xcomp*self.bouncefriction,0,prepforce)
        if prepforce != [0,0]:
            self.prepforce = prepforce
            self.velocity = self.applyforce(prepforce[0],prepforce[1],self.velocity)

collision = True
scale = 10
forcelinered = 10
objects = [REC(random.randint(0+scale,screenw-scale),random.randint(0+scale,screenh-scale),random.randint(1,3),random.randint(1,3),scale,screenw,screenh,a) for a in range(100)]
recselec = []
prepforce = [[] for a in range(len(objects))]
paused = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if paused: paused = False
                else: paused = True
    screen.fill((255,255,255))
    for b in range(screenw//scale):
        pygame.draw.line(screen,(240,240,240),(b*scale,0),(b*scale,screenh),1)
    for b in range(screenh//scale):
        pygame.draw.line(screen,(240,240,240),(0,b*scale),(screenw,b*scale),1)
        
    objrects = []
    for a in objects:
        if not paused:
            a.move(scale)
        a.draw(scale,forcelinered)
        objrects.append(a.rect)
        
    if pygame.key.get_pressed()[pygame.K_LSHIFT]: shift = True
    else: shift = False
    prsd = pygame.mouse.get_pressed()
    mpos = pygame.mouse.get_pos()
    
    if prsd[0] or prsd[1]:
        if prsd[1]: shift = True
        if not shift:
            for a in objects:
                a.selected = False
            recselec = []
        seldon = False
        for a in range(len(objrects)-1,-1,-1):
            if objrects[a].collidepoint(mpos) or prsd[1]:
                if not seldon:
                    if not a in recselec: recselec.append(a)
                    objects[a].selected = True
                    if not shift: seldon = True
                    
    if prsd[2] and recselec != []:
        for a in recselec:
            prepforce[a] = []
            prepforce[a].append(objects[a].x+objects[a].w/2)
            prepforce[a].append(objects[a].y+objects[a].h/2)
            prepforce[a].append(mpos[0])
            prepforce[a].append(mpos[1])
    if recselec!=[] and not prsd[2]:
        for a in recselec:
            if prepforce[a]!=[]:
                objects[a].selected = False
                angle = math.atan((prepforce[a][3]-prepforce[a][1])/(prepforce[a][2]-prepforce[a][0]))
                if prepforce[a][2]<prepforce[a][0]: angle+=math.pi
                force = math.sqrt((prepforce[a][3]-prepforce[a][1])**2+(prepforce[a][2]-prepforce[a][0])**2)
                objects[a].velocity = objects[a].applyforce(force/scale*forcelinered,angle,objects[a].velocity)
                prepforce[a] = []
                recselec.remove(a)
    if collision:
        collided = []
        for a in range(len(objects)):
            for b in range(len(objects)):
                if a!=b:
                    if not [a,b] in collided:
                        if objrects[a].colliderect(objrects[b]):
                            objects[a].rectbounce(objects[b])
                            collided.append([b,a])
                        
    for a in prepforce:
        if a!=[]:
            pygame.draw.line(screen,(0,0,255),(a[0],a[1]),(a[2],a[3]),2)
    pygame.display.flip()
    clock.tick(60)











    

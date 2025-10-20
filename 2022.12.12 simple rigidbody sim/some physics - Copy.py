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

def makerec(widthr,heightr,fixed):
    if fixed:
        return [random.randint(widthr*scale/2,screenw-widthr*scale/2),random.randint(heightr*scale/2,screenh-heightr*scale/2),random.randint(1,widthr)*scale,random.randint(1,heightr)*scale]
    else:
        w = random.random()
        while w<0.1: w = random.random()
        h = random.random()
        while h<0.1: h = random.random()
        return [random.randint(0,screenw-widthr*scale),random.randint(0,screenh-scale*3),widthr*scale*w,heightr*scale*h]
    
def genobjects(numofobjects,scale,widthr,heightr,fixed):
    objects = []
    reclis = []
    for a in range(numofobjects):
        ranrec = makerec(widthr,heightr,fixed)
        count = 0
        while pygame.Rect(ranrec).collidelistall(reclis):
            count+=1
            if count == 1000:
                return objects
            ranrec = makerec(widthr,heightr,fixed)
        objects.append(REC(ranrec[0],ranrec[1],ranrec[2]/scale,ranrec[3]/scale,scale,screenw,screenh,a))
        reclis.append(pygame.Rect(ranrec))
    return objects

def linecross(L1,L2):
    #print(L1,L2)
##    x1,x2,x3,x4,y1,y2,y3 ,y4 = L1[0][0],L1[1][0],L2[0][0],L2[1][0],L1[0][1],L1[1][1],L2[0][1],L2[1][1]
##    xcross = (x1*(x3*(-2*y1+y2+2*y3-y4)+x4*(2*y1-y2-y3))+x2*(x3*(y1-2*y3+y4)+x4*(y3-y1)))/(y3*(x1-x2)+y4*(x2-x1)+y1*(x4-x3)+y2*(x3-x4))
    a,b,c,d,e,f,g,h = L1[0][0],L1[1][0],L2[0][0],L2[1][0],L1[0][1],L1[1][1],L2[0][1],L2[1][1]
    try:
        xcross = (a*(c*(h-f)+d*(f-g))+b*(c*(e-h)+d*(g-e)))/((g*(b-a)+h*(a-b)+e*(c-d)+f*(d-c)))
        if abs(a-b) < 0.001:
            ycross = (xcross-c)*((g-h)/(c-d))+g
        else:
            ycross = ((e-f)*(xcross-a))/(a-b)+e

        dis = 0.1
        if a<b:
            if xcross<a-dis or xcross>b+dis:
                return False,1
        elif b<a:
            if xcross<b-dis or xcross>a+dis:
                return False,2
        if c<d:
            if xcross<c-dis or xcross>d+dis:
                return False,3
        elif d<c:
            if xcross<d-dis or xcross>c+dis:
                return False,4
        if e<f:
            if ycross<e-dis or ycross>f+dis:
                return False,5
        elif f<e:
            if ycross<f-dis or ycross>e+dis:
                return False,6
        if g<h:
            if ycross<g-dis or ycross>h+dis:
                return False,7
        elif h<g:
            if ycross<h-dis or ycross>g+dis:
                return False,8

        return True,xcross,ycross
    except:
        return False,9

class REC:
    def __init__(self,x,y,w,h,scale,screenw,screenh,id):
        self.x = x
        self.y = y
        self.w = w*scale
        self.h = h*scale
        self.screenrec = [[[0,0],[screenw,0]],[[screenw,0],[screenw,screenh]],[[screenw,screenh],[0,screenh]],[[0,screenh],[0,0]]]
        self.rect = pygame.Rect(self.x,self.y,self.w,self.h)
        self.screenw = screenw
        self.screenh = screenh
        self.scale = scale
        co = random.randint(70,150)
        self.col = (co,co,co)
        self.prevcords = [self.x,self.y]
        self.velocity = [0,0,0]
        self.angle = 0
        self.prepforce = [0,0]
        self.bouncefriction = -0.5
        self.airres = 0.999
        self.friction = 0.99
        self.density = 1
        self.id = id
        self.mass = w*h*self.density
        self.selected = False
        self.cornerlength = math.sqrt((self.h/2)**2+(self.w/2)**2)
        self.cornerangle = math.atan((self.h/2)/(self.w/2))
        self.collisionpoints = []
        self.genrec()
    def genrec(self):
        self.cornerpoints = [[self.x-self.cornerlength*math.cos(self.cornerangle+self.angle),self.y-self.cornerlength*math.sin(self.cornerangle+self.angle)],[self.x+self.cornerlength*math.sin(math.pi/2-self.cornerangle+self.angle),self.y-self.cornerlength*math.cos(math.pi/2-self.cornerangle+self.angle)],[self.x+self.cornerlength*math.cos(self.cornerangle+self.angle),self.y+self.cornerlength*math.sin(self.cornerangle+self.angle)],[self.x-self.cornerlength*math.sin((math.pi/2-self.cornerangle)+self.angle),self.y+self.cornerlength*math.cos((math.pi/2-self.cornerangle)+self.angle)]]
        w = max([self.cornerpoints[a][0] for a in range(len(self.cornerpoints))])-min([self.cornerpoints[a][0] for a in range(len(self.cornerpoints))])
        h = max([self.cornerpoints[a][1] for a in range(len(self.cornerpoints))])-min([self.cornerpoints[a][1] for a in range(len(self.cornerpoints))])
        self.hitbox = pygame.Rect(min([self.cornerpoints[a][0] for a in range(len(self.cornerpoints))]),min([self.cornerpoints[a][1] for a in range(len(self.cornerpoints))]),w,h)
        self.hitboxpoints = [[[self.hitbox.x,self.hitbox.y],[self.hitbox.x+self.hitbox.width,self.hitbox.y]],[[self.hitbox.x+self.hitbox.width,self.hitbox.y],[self.hitbox.x+self.hitbox.width,self.hitbox.y+self.hitbox.height]],[[self.hitbox.x+self.hitbox.width,self.hitbox.y+self.hitbox.height],[self.hitbox.x,self.hitbox.y+self.hitbox.height]],[[self.hitbox.x,self.hitbox.y+self.hitbox.height],[self.hitbox.x,self.hitbox.y]]]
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
        self.genrec()
        #if self.selected: pygame.draw.rect(screen,(0,0,0),pygame.Rect(self.x-2,self.y-2,self.w+4,self.h+4))
        #pygame.draw.rect(screen,self.col,pygame.Rect(self.x,self.y,self.w,self.h))
        pygame.draw.polygon(screen,self.col,self.cornerpoints)
        if True:
            pygame.draw.line(screen,(255,0,0),(self.hitbox.x+self.hitbox.width/2,self.hitbox.y+self.hitbox.height/2),(self.hitbox.x+self.hitbox.width/2+(self.x-self.prevcords[0])*60/forcelinered,self.hitbox.y+self.hitbox.height/2+(self.y-self.prevcords[1])*60/forcelinered),3)
##        pygame.draw.rect(screen,(0,255,0),self.hitbox,2)
##        for a in self.collisionpoints:
##            pygame.draw.circle(screen,(0,0,255),a,5)
        #pygame.draw.line(screen,(0,255,0),(self.x+self.w/2,self.y+self.h/2),(self.x+self.w/2+self.prepforce[0]*math.cos(self.prepforce[1]),self.y+self.h/2+self.prepforce[0]*math.sin(self.prepforce[1])),3)
        
    def move(self,scale,objects,collision):
        #print(self.velocity)
        self.prevcords = [self.x,self.y]
        self.velocity[1]+=9.81/60
        self.velocity[0]*=self.airres
        self.velocity[1]*=self.airres
        self.velocity[2]*=0.9#**self.velocity[2]
        self.angle+=self.velocity[2]/60*scale
        self.x+=self.velocity[0]/60*scale
        if collision: self.kickout('self.x',self.velocity[0]/60*scale,objects,scale)
        self.y+=self.velocity[1]/60*scale
        if collision: self.kickout('self.y',self.velocity[1]/60*scale,objects,scale)
        self.bounce(objects)
        self.rect = pygame.Rect(self.x,self.y,self.w,self.h)
        
    def edgecheck(self):
        self.collisionpoints = []
        self.wallhit = []
        pc = -1
        for c in range(len(self.screenrec)):
            lc = c
            for ca in range(len(self.cornerpoints)):
                temp = linecross(self.screenrec[c],[self.cornerpoints[ca-1],self.cornerpoints[ca]])
                if temp[0]!=False:
                    self.collisionpoints.append([temp[1],temp[2]])
                    if lc!=pc:
                        self.wallhit.append(c)
                    lc = pc
            pc = -1    
    def bounce(self,objects):
        self.xc = self.hitbox.x+self.hitbox.width/2
        self.yc = self.hitbox.y+self.hitbox.height/2
        self.edgecheck()
        avcolpoint = []
        #print(self.collisionpoints)
        if len(self.collisionpoints)>0:
            if len(self.collisionpoints)%2 == 0:
                if self.collisionpoints!=[]:
                    for b in range(len(self.collisionpoints)//2):
                        avcolpoint.append([(self.collisionpoints[b*2][0]+self.collisionpoints[b*2+1][0])/2,(self.collisionpoints[b*2][1]+self.collisionpoints[b*2+1][1])/2])
            else:
                for b in range(len(self.collisionpoints)//2):
                    avcolpoint.append([(self.collisionpoints[b*2][0]+self.collisionpoints[b*2+1][0])/2,(self.collisionpoints[b*2][1]+self.collisionpoints[b*2+1][1])/2])
                avcolpoint.append(self.collisionpoints[-1])
        #print(self.wallhit,avcolpoint)
        if len(self.wallhit)>0:
            for b in range(len(self.wallhit)):
                if self.wallhit[b] == 0:
                    self.y = self.hitbox.height/2
                    self.velocity[1]*=self.bouncefriction
                    self.velocity[0]*=self.friction
                elif self.wallhit[b] == 1:
                    self.x = screenw-self.hitbox.width/2
                    self.velocity[0]*=self.bouncefriction
                    self.velocity[1]*=self.friction
                elif self.wallhit[b] == 2:
                    self.y = screenh-self.hitbox.height/2
                    self.velocity[1]*=self.bouncefriction
                    self.velocity[0]*=self.friction
                elif self.wallhit[b] == 3:
                    self.x = self.hitbox.width/2
                    self.velocity[0]*=self.bouncefriction
                    self.velocity[1]*=self.friction
            for b in range(len(avcolpoint)):
                dis = math.sqrt((avcolpoint[b][0]-self.xc)**2+(self.yc-avcolpoint[b][1])**2)
                #print(self.velocity[((self.wallhit[b%len(self.wallhit)]+1)%2)],dis,math.sin(math.atan((avcolpoint[b][0]-self.xc)/(self.yc-avcolpoint[b][1]))))

                self.velocity[2]+=dis*self.velocity[((self.wallhit[b%len(self.wallhit)]+1)%2)]*math.sin(math.atan((avcolpoint[b][0]-self.xc)/(self.yc-avcolpoint[b][1])))/60/50*self.bouncefriction
                #self.velocity[2]+=(math.tan((avcolpoint[b][0]-self.xc)/(self.yc-avcolpoint[b][1])))*self.velocity[(self.wallhit[b%len(self.wallhit)]%2)]/60
            
##        if self.y+self.hitbox.height/2>screenh:
##            self.y = screenh-self.hitbox.height/2
##            self.velocity[1]*=self.bouncefriction
##            self.velocity[0]*=self.friction
##            self.velocity[2]+=math.tan(self.xc)
##        elif self.hitbox.y<0:
##            self.y = self.hitbox.height/2
##            self.velocity[1]*=self.bouncefriction
##            self.velocity[0]*=self.friction
##        if self.x+self.hitbox.width/2>screenw:
##            self.x = screenw-self.hitbox.width/2
##            self.velocity[0]*=self.bouncefriction
##            self.velocity[1]*=self.friction
##        elif self.hitbox.x<0:
##            self.x = self.hitbox.width/2
##            self.velocity[0]*=self.bouncefriction
##            self.velocity[1]*=self.friction
            
    def kickout(self,datatype,kicksize,objects,scale):
        count = 0
        exec('orig = '+datatype)
        data = self.collidecheck(objects)
        if data[0]:
            if datatype == 'self.x':
                if abs(self.mass*self.velocity[0]+data[1]*objects[data[2]].velocity[0]) < 0.00001:
                    self.velocity[0] = 0
                    objects[data[2]].velocity[0] = 0
                else:
                    #print('system has',self.velocity[0]*self.mass+objects[data[2]].velocity[0]*data[1],data[2],'has ',end='')
                    self.velocity[0] = ((self.velocity[0]*self.mass+objects[data[2]].velocity[0]*data[1])*(data[1]/(self.mass+data[1])))/(self.mass)*self.bouncefriction
                    objects[data[2]].velocity[0] = ((self.velocity[0]*self.mass+objects[data[2]].velocity[0]*data[1]))*(self.mass/(self.mass+data[1]))/(data[1])*self.bouncefriction
##                    self.velocity[0] = (self.velocity[0]*self.mass+objects[data[2]].velocity[0]*data[1])*0.5/(self.mass)*self.bouncefriction
##                    objects[data[2]].velocity[0] = (self.velocity[0]*self.mass+objects[data[2]].velocity[0]*data[1])*0.5/(data[1])*self.bouncefriction

                    self.velocity[1]*=self.friction
                    objects[data[2]].velocity[1]*=self.friction
                    #print(objects[data[2]].velocity[0]*data[1],self.id,'has',self.velocity[0]*self.mass)
            elif datatype == 'self.y':
                if abs(self.mass*self.velocity[1]+data[1]*objects[data[2]].velocity[1]) < 0.00001:
                    self.velocity[1] = 0
                    objects[data[2]].velocity[1] = 0
                else:
                    self.velocity[1] = ((self.velocity[1]*self.mass+objects[data[2]].velocity[1]*data[1]))*(self.mass/(self.mass+data[1]))/(self.mass+data[1])*self.bouncefriction
                    objects[data[2]].velocity[1] = ((self.velocity[1]*self.mass+objects[data[2]].velocity[1]*data[1]))*(data[1]/(self.mass+data[1]))/(self.mass+data[1])*self.bouncefriction
                    self.velocity[0]*=self.friction
                    objects[data[2]].velocity[0]*=self.friction
            while self.collidecheck(objects)[0]:
                exec(datatype+'-=kicksize*0.1')
                count+=1
                if count>1000:
                    #print(kicksize)
                    #exec(datatype+'=orig')
                    break

    def collidecheck(self,objects):     
        self.rect = pygame.Rect(self.x,self.y,self.w,self.h)
        for a in range(len(objects)):
            if objects[a].id != self.id:
                if self.rect.colliderect(objects[a].rect):
                    return True,objects[a].mass,a
        return False,1


collision = False
scale = 100
forcelinered = 10

objects = genobjects(1,scale,3,3,True)

recselec = []
prepforce = [[] for a in range(len(objects))]
paused = True
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if paused: paused = False
                else: paused = True
    screen.fill((255,255,255))
##    if not paused:
##        if random.random()>0.98:print('')
    for b in range(screenw//scale):
        pygame.draw.line(screen,(240,240,240),(b*scale,0),(b*scale,screenh),1)
    for b in range(screenh//scale):
        pygame.draw.line(screen,(240,240,240),(0,b*scale),(screenw,b*scale),1)
        
    objrects = []
    for a in objects:
        if not paused:
            a.move(scale,objects,collision)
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
            if objects[a].hitbox.collidepoint(mpos) or prsd[1]:
                if not seldon:
                    if not a in recselec: recselec.append(a)
                    objects[a].selected = True
                    if not shift: seldon = True
                    
    if prsd[2] and recselec != []:
        for a in recselec:
            prepforce[a] = []
            prepforce[a].append(objects[a].hitbox.x+objects[a].hitbox.width/2)
            prepforce[a].append(objects[a].hitbox.y+objects[a].hitbox.height/2)
            prepforce[a].append(mpos[0])
            prepforce[a].append(mpos[1])
    if recselec!=[] and not prsd[2]:
        for a in recselec:
            if prepforce[a]!=[]:
                objects[a].selected = False
                objects[a].velocity[1]+=(prepforce[a][3]-prepforce[a][1])/60/objects[a].mass*forcelinered
                objects[a].velocity[0]+=(prepforce[a][2]-prepforce[a][0])/60/objects[a].mass*forcelinered
                prepforce[a] = []
                recselec.remove(a)
                        
    for a in prepforce:
        if a!=[]:
            pygame.draw.line(screen,(0,0,255),(a[0],a[1]),(a[2],a[3]),2)
    pygame.display.flip()
    clock.tick(60)











    

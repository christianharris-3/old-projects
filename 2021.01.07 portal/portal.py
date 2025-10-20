import pygame,math,random
pygame.init()

screen = pygame.display.set_mode((840,520))
done = False
clock = pygame.time.Clock()

class portal_particle:
    def __init__(self,x,y,angle,col):
        self.x = x
        self.y = y
        self.angle = angle
        self.col = col
        self.hit = False
    def draw(self):
        if not self.hit:
            if self.col == 'O': pygame.draw.circle(screen,(255,100,0),(self.x,self.y),3)
            elif self.col == 'B': pygame.draw.circle(screen,(0,0,255),(self.x,self.y),3)
    def move(self,surfaces,blue_portal,orange_portal):
        if not self.hit:
            col,col_with = self.collide(surfaces)
            if col:
                while col:
                    self.x+=math.sin((self.angle*math.pi)/180)
                    self.y+=math.cos((self.angle*math.pi)/180)
                    col,col_with = self.collide(surfaces)
                self.x-=math.sin((self.angle*math.pi)/180)
                self.y-=math.cos((self.angle*math.pi)/180)
                col,col_with = self.collide(surfaces)
                distances = [self.y-col_with.y,col_with.x+20-self.x,col_with.y+20-self.y,self.x-col_with.x]
                smol = distances[0]
                for a in distances:
                    if a<smol: smol = a
                if self.col == 'B': blue_portal = [col_with,distances.index(smol)]
                else: orange_portal = [col_with,distances.index(smol)]
                self.hit = True
            self.x-=math.sin((self.angle*math.pi)/180)*15
            self.y-=math.cos((self.angle*math.pi)/180)*15
        return blue_portal,orange_portal
    def collide(self,surfaces):
        collis = []
        for a in surfaces:
            if pygame.Rect(a.x-1,a.y-1,21,21).collidepoint(self.x,self.y):
                collis.append(a)
        print(collis)
        if len(collis) == 1:
            return True,collis[0]
        return False,0
        
class player:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.jprs = True
        self.x_speed = 0
        self.y_speed = 0
        self.width = 16
        self.height = 20
        self.angle = 0
        self.portal_cooldown = 2
        self.player = pygame.image.load('player.png').convert()
        self.gun = pygame.image.load('portal gun.png').convert()
        self.player.set_colorkey((255,255,255))
        self.gun.set_colorkey((255,255,255))
    def draw(self):
        screen.blit(self.player,(self.x,self.y))
        n_gun = self.gun
        if self.angle%360<180:
            n_gun = pygame.transform.flip(n_gun,True,False)
        n_gun = pygame.transform.rotate(n_gun,self.angle)
        n_gun_r = n_gun.get_rect()
        n_gun_r.center = (int(self.x+self.width/2),int(self.y+self.width/2))
        n_gun_r.x-=math.sin((self.angle*math.pi)/180)*15
        n_gun_r.y-=math.cos((self.angle*math.pi)/180)*15
        screen.blit(n_gun,n_gun_r)
    def shoot(self,portal_shots,b_press):
        mprs = pygame.mouse.get_pressed()
        if mprs[0] and not b_press[0]:
            portal_shots.append(portal_particle(self.x-math.sin((self.angle*math.pi)/180),self.y-math.cos((self.angle*math.pi)/180),self.angle,'B'))
            b_press[0] = True
        if mprs[2] and not b_press[1]:
            portal_shots.append(portal_particle(self.x-math.sin((self.angle*math.pi)/180),self.y-math.cos((self.angle*math.pi)/180),self.angle,'O'))
            b_press[1] = True
        return portal_shots,b_press
    def move(self,surfaces,orange_portal,blue_portal):
        mpos = pygame.mouse.get_pos()
        yyy = (self.y-mpos[1])
        if yyy == 0:
            yyy = 1
        self.angle=int(math.degrees(math.atan(((self.x-mpos[0])/yyy))))
        if yyy<0:
            self.angle+=180

        kprs = pygame.key.get_pressed()
        if kprs[pygame.K_w] and not self.jprs:
            self.y_speed=-4.5
            self.jprs = True
        if self.y_speed<30:
            self.y_speed+=0.3
        if kprs[pygame.K_s]:
            self.y_speed+=1
        self.y+=self.y_speed
        col,bounce = self.collide_y(surfaces)
        self.portal_thru(orange_portal,blue_portal)
        if col:
            if not self.moved:
                self.y-=bounce
                self.y_speed = 0
                self.jprs = False
            if kprs[pygame.K_a]: self.x_speed-=1
            if kprs[pygame.K_d]: self.x_speed+=1
            self.x_speed*=0.8
            #while self.x_speed>5 or self.x_speed<-5:
                #self.x_speed*=0.8
        else:
            jprs = True
            if kprs[pygame.K_a]: self.x_speed-=0.05
            if kprs[pygame.K_d]: self.x_speed+=0.05
        self.x+=self.x_speed
        col,bounce = self.collide_x(surfaces)
        self.portal_thru(orange_portal,blue_portal)
        if col and not self.moved:
            self.x-=bounce
            self.x_speed = 0
    def collide_y(self,surfaces):
        for a in surfaces:
            if pygame.Rect(a.x,a.y,20,20).colliderect(pygame.Rect(self.x,self.y,self.width,self.height)):
                if self.y_speed>0:
                    return True,(self.y+self.height)-a.y
                else:
                    return True,self.y-(a.y+20)
        return False,0
    def collide_x(self,surfaces):
        for a in surfaces:
            if pygame.Rect(a.x,a.y,20,20).colliderect(pygame.Rect(self.x,self.y,self.width,self.height)):
                if self.x_speed>0:
                    return True,(self.x+self.width)-a.x
                else:
                    return True,self.x-(a.x+20)
        return False,0
    def portal_thru(self,po,pb):
        self.portal_cooldown+=1
        self.moved = False
        if self.portal_cooldown >20:
            portul = False
            if po != [] and po != []:
                if po[1] == 0 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(po[0].x,po[0].y-2,20,4)) and self.y_speed>0: portul = 'B'
                elif po[1] == 1 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(po[0].x+18,po[0].y,4,20)) and self.x_speed<0: portul = 'B'
                elif po[1] == 2 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(po[0].x,po[0].y+18,20,4)) and self.y_speed<0: portul = 'B'
                elif po[1] == 3 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(po[0].x-2,po[0].y,4,20)) and self.x_speed>0: portul = 'B'

                if pb[1] == 0 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(pb[0].x,pb[0].y-2,20,4)) and self.y_speed>0: portul = 'O'
                elif pb[1] == 1 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(pb[0].x+18,pb[0].y,4,20)) and self.x_speed<0: portul = 'O'
                elif pb[1] == 2 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(pb[0].x,pb[0].y+18,20,4)) and self.y_speed<0: portul = 'O'
                elif pb[1] == 3 and pygame.Rect(self.x,self.y,self.width,self.height).colliderect(pygame.Rect(pb[0].x-2,pb[0].y,4,20)) and self.x_speed>0: portul = 'O'
            if portul != False:
                self.portal_cooldown = 0
                if portul == 'B' and pb != []:
                    if pb[1] == 0: self.x,self.y = pb[0].x,pb[0].y-20
                    if pb[1] == 1: self.x,self.y = pb[0].x+20,pb[0].y
                    if pb[1] == 2: self.x,self.y = pb[0].x,pb[0].y+20
                    if pb[1] == 3: self.x,self.y = pb[0].x-20,pb[0].y
                    self.x_speed,self.y_speed = portal_traj_decode(portal_traj_encode(self.x_speed,self.y_speed,po[1]),pb[1])

                elif portul == 'O' and po != []:
                    if po[1] == 0: self.x,self.y = po[0].x,po[0].y-20
                    if po[1] == 1: self.x,self.y = po[0].x+20,po[0].y
                    if po[1] == 2: self.x,self.y = po[0].x,po[0].y+20
                    if po[1] == 3: self.x,self.y = po[0].x-20,po[0].y
                    self.x_speed,self.y_speed = portal_traj_decode(portal_traj_encode(self.x_speed,self.y_speed,pb[1]),po[1])
                self.moved = True
                self.jprs = True
            
class block:
    def __init__(self,x,y,portalable):
        self.x = x
        self.y = y
        self.portable = portalable
        self.surface = pygame.image.load('surface.png').convert()
    def draw(self):
        screen.blit(self.surface,(self.x,self.y))

def portal_traj_encode(xt,yt,angle):
    while angle<3:
        temp = yt
        yt = xt*-1
        xt = temp
        angle+=1
    return [xt,yt]
def portal_traj_decode(ts,angle):
    xt = ts[0]
    yt = ts[1]
    current = 3
    while angle!=current:
        temp = xt
        xt = yt*-1
        yt = temp
        current-=1
    return xt*-1,yt*-1

def b_prs(b_press):
    kprs = pygame.mouse.get_pressed()
    if b_press[0] and not kprs[0]:
        b_press[0] = False
    if b_press[1] and not kprs[2]:
        b_press[1] = False
    return b_press

def portal_draw(portal,rgb):
    if portal[1] == 0: pygame.draw.line(screen,rgb,(portal[0].x,portal[0].y),(portal[0].x+20,portal[0].y),5)
    elif portal[1] == 1: pygame.draw.line(screen,rgb,(portal[0].x+20,portal[0].y),(portal[0].x+20,portal[0].y+20),5)
    elif portal[1] == 2: pygame.draw.line(screen,rgb,(portal[0].x,portal[0].y+20),(portal[0].x+20,portal[0].y+20),5)
    elif portal[1] == 3: pygame.draw.line(screen,rgb,(portal[0].x,portal[0].y),(portal[0].x,portal[0].y+20),5)

    
blue_portal = []
orange_portal = []
portal_shots = []
b_press = [False,False]
player = player(400,400)
surfaces = [block(x*20,500,True) for x in range(200)]
for a in range(25):
    surfaces.append(block(0,a*20,True))
for a in range(25):
    surfaces.append(block(820,a*20,True))
for a in range(40):
    surfaces.append(block(20+a*20,0,True))
for a in range(24):
    surfaces.append(block(400,20+a*20,True))
        
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((255,255,255))
    for a in surfaces:
        a.draw()
    for a in portal_shots:
        a.draw()
        blue_portal,orange_portal = a.move(surfaces,blue_portal,orange_portal)
    player.draw()
    player.move(surfaces,orange_portal,blue_portal)
    if blue_portal!=[]: portal_draw(blue_portal,(0,0,255))
    if orange_portal!=[]: portal_draw(orange_portal,(255,100,0))
    portal_shots,b_press = player.shoot(portal_shots,b_press)
    b_press = b_prs(b_press)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()

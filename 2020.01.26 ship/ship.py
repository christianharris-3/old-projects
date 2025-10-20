import pygame, random
pygame.init()
screen = pygame.display.set_mode((1200,800))
clock = pygame.time.Clock()
player_image = pygame.image.load('ship_img.png').convert()
shark_image = pygame.image.load('shark_img.png').convert()
ball_image = pygame.image.load('hun_img.png').convert()
coin_image = pygame.image.load('coin_img.png').convert()
ball_image.set_colorkey((255,255,255))
player_image.set_colorkey((255,255,255))
shark_image.set_colorkey((255,255,255))
coin_image.set_colorkey((255,255,255))

class shipc(pygame.sprite.Sprite):
    def __init__(self,x,y,rotation):
        super().__init__()
        self.image = player_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = x
        self.y = y
        self.xm = 0
        self.ym = 0
        self.rotation = rotation
        
    def move(self,particals,buls,ball_group):
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT]:
            pygame.transform.flip(screen,True,False)
            self.xm-=4
            particals.append(water(self.x+random.randint(0,80),self.y+60))
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        if pressed[pygame.K_RIGHT]:
            pygame.transform.flip(screen,self.x,self.y)
            self.xm+=4
            particals.append(water(self.x+random.randint(0,80),self.y+60))
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        if pressed[pygame.K_DOWN]:
            self.ym+=4
            particals.append(water(self.x+random.randint(0,80),self.y+60))
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        if pressed[pygame.K_UP]:
            self.ym-=4
            particals.append(water(self.x+random.randint(0,80),self.y+60))
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        if pressed[pygame.K_SPACE]:
            buls.append(cannon_ball(self.x+75,self.y+57))
            ball_group.add(buls[len(buls)-1])
        if random.randint(0,2) == 0:
            particals.append(water(self.x+random.randint(0,80),self.y+70))
        particals.append(water(random.randint(0,1200),random.randint(0,800)))
        if self.ym>20: self.ym = 20
        elif self.ym<-20: self.ym = -20
        if self.xm>20: self.xm = 20
        elif self.xm<-20: self.xm = -20
        if self.ym>0:
            self.ym-=1
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        elif self.ym<0:
            self.ym+=1
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        if self.xm>0:
            self.xm-=1
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        elif self.xm<0:
            self.xm+=1
            particals.append(water(self.x+random.randint(0,80),self.y+60))
        self.y+=self.ym
        self.x+=self.xm
        self.rect.x = self.x
        self.rect.y = self.y
        return particals,buls,ball_group

class water:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.an = 0
    def animate(self):
        if self.an<20:
            self.an+=1
            self.x+=random.randint(-2,2)
            self.y+=random.randint(-2,2)
            pygame.draw.rect(screen, (40, 50, 255), pygame.Rect(self.x, self.y, 3, 3))
            return False
        else:
            return True

class cannon_ball(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = ball_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = x
        self.y = y
        self.xm = random.randint(35,45)
        self.ym = random.randint(15,20)
        self.ys = y+3
        
    def move(self):
        self.x+=self.xm
        if self.xm>10:
            self.xm-=2
        self.y-=self.ym
        self.ym-=2
        self.rect.x = self.x
        self.rect.y = self.y
        if self.y>self.ys+random.randint(0,100):
            return True,self.x,self.y
        else:
            return False,1

class shark(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = shark_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = x
        self.y = y
        self.h = 0
        self.up = True
    def move(self):
        self.x-=5
        if self.up:
            self.h+=1
            if self.h>20:
                self.up = False
        else:
            self.h-=1
            if self.h<0:
                self.up = True
        self.rect.x = self.x
        self.rect.y = self.y+self.h

    def water_particals(self,particals):
        for i in range(2):
            particals.append(water(random.randint(self.x,self.x+60),self.y+30))
        return particals

class coin(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image = coin_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.x = x
        self.y = y
def code():
    particals = []
    sharks = []
    coins = []
    shark_group = pygame.sprite.Group()
    ball_group = pygame.sprite.Group()
    coin_group = pygame.sprite.Group()
    ship = shipc(400,400,10)
    shipg = pygame.sprite.Group()
    shipg.add(ship)
    buls = []
    score = 0
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((0,0,255))
        if random.randint(0,10) == 0:
            s = shark(1250,random.randint(0,800))
            sharks.append(s)
            shark_group.add(s)
        dels = 0
        for i in sharks:
            i.move()
            particals = i.water_particals(particals)
            if i.x<-100:
                dels+=1
        for i in range(dels):
            del sharks[i]
            
        shark_group.draw(screen)
        particals,buls,ball_group = ship.move(particals,buls,ball_group)
        ball_group.draw(screen)
        dels = 0
        for i in range(len(particals)):
            if particals[i].animate():
                dels+=1
        for i in range(dels):
            del particals[0] 
        dels = 0
        for i in range(len(buls)):
            cannonlist = buls[i].move()
            cannonvar = cannonlist[0]
            shark_kill_list = []
            if cannonvar:
                dels+=1
                for q in range(len(sharks)-1):
                    if pygame.sprite.collide_rect(buls[i], sharks[q]):
                        shark_kill_list.append(sharks[q])
                for q in shark_kill_list:
                    shark_group.remove(q)
                    sharks.remove(q)
                    c = coin(buls[0].x,buls[0].y)
                    coins.append(c)
                    coin_group.add(c)
                for i in range(5):
                    particals.append(water(cannonlist[1]+random.randint(-5,5),cannonlist[2]+random.randint(-5,5)))
        for delete in ball_group:
            if dels>0:
                ball_group.remove(delete)
                del buls[0]
                dels-=1
        shipg.draw(screen)
        coin_group.draw(screen)
        for shar in sharks:
            if pygame.sprite.collide_rect(ship, shar):
                done =  True
        dels = []
        for i in coins:
            if pygame.sprite.collide_rect(ship, i):
                dels.append(i)
        for i in dels:
            coins.remove(i)
            coin_group.remove(i)
            score+=1
        pygame.display.flip()
        clock.tick(30)
    print(score)


while 1:
    code()

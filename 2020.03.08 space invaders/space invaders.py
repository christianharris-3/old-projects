import pygame,math
pygame.init()
screen = pygame.display.set_mode((1200, 800))
done = False
clock = pygame.time.Clock()
images = [pygame.image.load('invader 10.png').convert(),pygame.image.load('invader 11.png').convert(),pygame.image.load('invader 00.png').convert(),pygame.image.load('invader 01.png').convert(),pygame.image.load('invader 20.png').convert(),pygame.image.load('invader 21.png').convert()]

class alien:
    def __init__(self,x,y,image,image2):
        self.x = x
        self.y = y
        self.image = image
        self.image2 = image2
    def draw(self,x,y,j):
        if j:
            screen.blit(self.image,(self.x+x,self.y+y))
        else:
            screen.blit(self.image2,(self.x+x,self.y+y))
            
class alien_block:
    def __init__(self):
        self.alienx = 0
        self.alieny = 0
        self.aliengrid = []
        self.alien_direction = 1
        self.alienimagetype = True
        self.count = 0
        self.countc = 20
        for y in range(5):
            self.aliengrid.append([])
            for x in range(11):
                if y == 0:
                    self.aliengrid[y].append(alien(50+x*75,100+y*60,images[2],images[3]))
                elif y == 2 or y == 1:
                    self.aliengrid[y].append(alien(50+x*75,100+y*60,images[0],images[1]))
                elif y == 3 or y == 4:
                    self.aliengrid[y].append(alien(50+x*75,100+y*60,images[4],images[5]))
    def moaw(self):
        for y in self.aliengrid:
            for x in y:
                if x!=0:
                    x.draw(self.alienx,self.alieny,self.alienimagetype)
        self.count+=1
        if self.count > self.countc:
            self.count = 0
            if self.alienimagetype:
                self.alienimagetype = False
            else:
                self.alienimagetype = True
            if self.alien_direction:
                self.alienx+=10
                if self.alienx == 300:
                    self.alien_direction = 0
                    self.alieny+=25
                    if self.alieny == 400:
                        return True
            else:
                self.alienx-=10
                if self.alienx == 0:
                    self.alien_direction = 1
                    self.alieny+=25
                    if self.alieny == 400:
                        return True
            self.update()
        return False
    def update(self):
        tempcount = 0
        for y in self.aliengrid:
            for x in y:
                if x != 0:
                    tempcount+=1
        self.countc = tempcount

class player:
    def __init__(self):
        self.x = 200
        self.count = 0
    def moaw(self,buls):
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT] and self.x>0:
            self.x-=5
        if pressed[pygame.K_RIGHT] and self.x<1150:
            self.x+=5
        if pressed[pygame.K_UP]:
            if self.count>30:
                buls.append(bullet(self.x+25))
                self.count = 0
        self.count+=1
        pygame.draw.rect(screen,(255,255,255),pygame.Rect(self.x,700,50,50))
        return buls

class bullet:
    def __init__(self,x):
        self.x = x
        self.y = 700
    def moaw(self):
        self.y-=5
        pygame.draw.line(screen,(255,255,255),(self.x,self.y),(self.x,self.y+15),3)

pl = player()
al = alien_block()
buls = []
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0, 0, 0))
    done = al.moaw()
    buls = pl.moaw(buls)
    for a in buls:
        a.moaw()
        for y in range(5):
            for x in range(11):
                if al.aliengrid[y][x]!=0:
                    if a.x>al.aliengrid[y][x].x and a.x<al.aliengrid[y][x].x+72 and a.y>al.aliengrid[y][x].y and a.y<al.aliengrid[y][x].y+48:
                        al.aliengrid[y][x]=0
                        buls.remove(a)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()

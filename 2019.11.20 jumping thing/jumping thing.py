
import pygame, random

pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
x = 30
y = 30
clock = pygame.time.Clock()


class block:
    def __init__(self,x,y,on):
        self.x = x
        self.y = y
        self.on = on

        
    def edges(self):
        if self.x>740:
            self.x = 740
        if self.x<0:
            self.x = 0
        if self.y>740:
            self.y = 740
        if self.y<0:
            self.y = 0

    def move(self):
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_UP]: self.y -= 3
        if pressed[pygame.K_DOWN]: self.y += 3
        if pressed[pygame.K_LEFT]: self.x -= 3
        if pressed[pygame.K_RIGHT]: self.x += 3
        if pressed[pygame.K_SPACE]:
            if self.on == 0:
                self.on = 1
                sizec = 15
                size = 0
                for w in range(0,15):
                    b.move()
                    screen.fill((0, 0, 0))
                    pygame.draw.rect(screen, (0, 0, 255), pygame.Rect(self.x-size, self.y-size, 60+(size*2), 60+(size*2)))
                    sizec-=2
                    size += sizec
                    for x in range(100):
                        al[x].draw()
                        al[x].move()
                        al[x].edges()
                    pygame.display.flip()
                    clock.tick(60)
                self.on = 0
            
    def draw(self):
        pygame.draw.rect(screen, (0, 0, 255), pygame.Rect(self.x, self.y, 60, 60))
        
    def jump(self):
        sizec = 25
        size = 0
        for w in range(0,25):
            screen.fill((0, 0, 0))
            pygame.draw.rect(screen, (0, 0, 255), pygame.Rect(self.x-size, self.y-size, 60+(size*2), 60+(size*2)))
            sizec-=2
            size += sizec
            pygame.display.flip()
            clock.tick(60)
            
class alien:
    def __init__(self,x,y,vx,vy,col):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.col = col 

    def draw(self):
        pygame.draw.circle(screen, (self.col, self.col, self.col),(self.x, self.y), 20)

    def move(self):
        self.vx += (random.randint(-1,1))
        self.vy += (random.randint(-1,1))
        self.x += self.vx
        self.y += self.vy
        if self.vy >3:
            self.vy=3
        if self.vy <-3:
            self.vy =- 3
        if self.vx >3:
            self.vx=3
        if self.vx <-3:
            self.vx = -3


    def edges(self):
        if self.x>780:
            self.x = 780
            self.vx -= (self.vx*2)
        if self.x<20:
            self.x = 20
            self.vx -= (self.vx*2)
        if self.y>780:
            self.y = 780
            self.vy -= (self.vy*2)
        if self.y<20:
            self.y = 20
            self.vy -= (self.vy*2)

b = block(100,100,0)

al = []

for x in range(100):
    a = alien((random.randint(20,780)),(random.randint(20,780)),0,0,random.randint(20,240))
    al.append(a)
    
while not done:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        done = True
        screen.fill((0, 0, 0))
        b.on = 0
        b.edges()
        b.move()
        b.draw()
        for x in range(100):
            al[x].draw()
            al[x].move()
            al[x].edges()
##        pressed = pygame.key.get_pressed()
##        if pressed[pygame.K_SPACE]:
##            b.jump()
        
        pygame.display.flip()
        clock.tick(60)

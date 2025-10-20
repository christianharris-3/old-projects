
import pygame, random, time

pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
x = 30
y = 30
clock = pygame.time.Clock()


class block:
    def __init__(self,x,y):
        self.x = x
        self.y = y

 
    def edges(self):
        if self.x>740:
            self.x = 740
        if self.x<0:
            self.x = 0
        if self.y>740:
            self.y = 740
        if self.y<450:
            self.y = 450

    def move(self):
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_UP]: self.y -= 3
        if pressed[pygame.K_DOWN]: self.y += 3
        if pressed[pygame.K_LEFT]: self.x -= 3
        if pressed[pygame.K_RIGHT]: self.x += 3

    def draw(self):
        pygame.draw.rect(screen, (0, 0, 255), pygame.Rect(self.x, self.y, 60, 60))

class bullet:
    def __init__(self,y,x):
        self.x = x
        self.y = y

    def draw(self):
        pygame.draw.line(screen, (0, 0, 255),(self.x, self.y),(self.x,self.y+10),1)
        
    def move(self):
        self.y -= 10

    def hit_test(self, alien):    
        return pygame.Rect(self.x,self.y,60,60).collidepoint((alien.x,alien.y))


    def check(self, bulletk, v):
        if self.y<0:
            bulletk.append(v)
    
            
            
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
        if self.y>400:
            self.y = 400
            self.vy -= (self.vy*2)
        if self.y<20:
            self.y = 20
            self.vy -= (self.vy*2)

b = block(100,100)
bul = []
al = []
wait = 0
bulletk = []
alien_num = 10
score = 0
                                                                                                                      
for x in range(alien_num):
    a = alien((random.randint(20,780)),(random.randint(20,780)),0,0,random.randint(20,240))
    al.append(a)
    
while not done:
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        done = True
        screen.fill((0, 0, 0))
        b.edges()
        b.move()
        b.draw()
                
        for x in range(len(al)):
            al[x].draw()
            al[x].move()
            al[x].edges()
            
        if wait > 0:
            wait -= 1
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_SPACE]:
            if wait==0:
                bu = bullet(b.y+30,b.x+30)
                bul.append(bu)
                wait = 1
        kill_alien = []
        bullet_kill = []
        killed = 0
        bulletk = []
        for v in range(len(bul)):
            bul[v].check(bulletk, v)
        for w in bulletk:
            del bul[w]
        for i in range(len(bul)):
            bul[i].move()
            bul[i].draw()
            for z in range(len(al)):
                if bul[i].hit_test(al[z]):
                    killed += 1
                    kill_alien.append(z)
                    bullet_kill.append(i)

                
        if killed > 0:
            kill_alien.sort()
            kill_alien.reverse()
            for k in kill_alien:
                if len(al)>k:
                    del al[k]
            bullet_kill.sort()
            bullet_kill.reverse()
            for t in range(len(bullet_kill)):
                if len(bul)>0:
                    del bul[0]
        score+=1
        if len(al)<1:
            done = True
                

        pygame.display.flip()
        clock.tick(60)

write=('your score was ' + str(score//alien_num))
write = str(write)
print(write)


pygame.display.set_mode((800, 800 )) .fill((0, 0, 255)) 
pygame.display.set_mode((800, 800 )) .blit(pygame.font.Font('freesansbold.ttf', 32) .render((write), True, (0,255,0), (0,0,255)),  pygame.font.Font('freesansbold.ttf', 32).render('GeeksForGeeks', True, (0,255,0), (0,0,255)) .get_rect()) 
pygame.display.update()

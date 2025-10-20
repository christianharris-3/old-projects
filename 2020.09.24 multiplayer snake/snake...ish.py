import pygame,math,time,random
pygame.init()
screen = pygame.display.set_mode((800, 800))
blue = pygame.image.load('confused_snake.png').convert()
green = pygame.image.load('angry_snake.png').convert()
clock = pygame.time.Clock()

class snake:
    def __init__(self,col,x,y,snum):
        self.snum = snum
        self.col = col
        self.sx = x
        self.sy = y
        self.xc = 0
        self.yx = -2
        self.di = 'UP'
        self.pdi = 'UP'
        self.snake = []
        self.itera = 0
        for a in range(1,4):
            self.snake.append((x,y+a*20))
    def moaw(self,ax,ay,other,ox,oy):
        done = False
        pres = pygame.key.get_pressed()
        if self.snum == 1:
            if pres[pygame.K_UP] and self.pdi != 'DOWN':
                self.di = 'UP'
            elif pres[pygame.K_DOWN] and self.pdi != 'UP':
                self.di = 'DOWN'
            elif pres[pygame.K_LEFT] and self.pdi != 'RIGHT':
                self.di = 'LEFT'
            elif pres[pygame.K_RIGHT] and self.pdi != 'LEFT':
                self.di = 'RIGHT'
        else:
            if pres[pygame.K_w] and self.pdi != 'DOWN':
                self.di = 'UP'
            elif pres[pygame.K_s] and self.pdi != 'UP':
                self.di = 'DOWN'
            elif pres[pygame.K_a] and self.pdi != 'RIGHT':
                self.di = 'LEFT'
            elif pres[pygame.K_d] and self.pdi != 'LEFT':
                self.di = 'RIGHT'
        if self.sx%20 == 0 and self.sy%20 == 0:
            if (self.sx,self.sy) != (ax,ay):
                del self.snake[-1]
            else:
                ax = random.randint(0,39)*20
                ay = random.randint(0,39)*20
                while (ay,ax) in self.snake and (ay,ax) in other:
                    ax = random.randint(0,39)*20
                    ay = random.randint(0,39)*20
            if (self.sx,self.sy) in self.snake or (self.sx,self.sy) in other or (self.sx,self.sy) == (ox,oy):
                done = True
            self.snake.insert(0,(self.sx,self.sy))
            if self.di == 'UP':
                self.yc = -2
                self.xc = 0
            elif self.di == 'DOWN':
                self.yc = 2
                self.xc = 0
            elif self.di == 'LEFT':
                self.xc = -2
                self.yc = 0
            elif self.di == 'RIGHT':
                self.xc = 2
                self.yc = 0
            if self.sx >= 800:
                self.sx = -20
            elif self.sx < 0:
                self.sx = 800
            if self.sy >= 800:
                self.sy = -20
            elif self.sy < 0:
                self.sy = 800
            self.itera = 0
            self.pdi = self.di
        for q in range(1,len(self.snake)-1):
            if (self.snake[q][1]-self.snake[q-1][1]) == 0:
                tempx = 0
            elif (self.snake[q][1]-self.snake[q-1][1])>0:
                tempx = -1
            else:
                tempx = 1
            if (self.snake[q][0]-self.snake[q-1][0]) == 0:
                tempy = 0
            elif (self.snake[q][0]-self.snake[q-1][0])>0:
                tempy = -1
            else:
                tempy = 1
            pygame.draw.rect(screen,self.col,pygame.Rect(self.snake[q][0]+tempy*self.itera+1,self.snake[q][1]+tempx*self.itera+1,18,18))
        if self.snum == 1:
            screen.blit(green,(self.sx+1,self.sy+1))
        else:
            screen.blit(blue,(self.sx+1,self.sy+1))
        self.sy+=self.yc
        self.sx+=self.xc
        self.itera+=2
        return ax,ay,done

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
        
def game():
    done = False
    ax = random.randint(0,39)*20
    ay = random.randint(0,39)*20
    sna1 = snake((0,255,0),200,400,1)
    sna2 = snake((0,0,255),400,400,2)
    itera = 0
    win = 'non'
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True                
        screen.fill((0, 0, 0))
        for b in range(40):
            for a in range(40):
                pygame.draw.rect(screen,(30,30,30),pygame.Rect(a*20+1,b*20+1,18,18))
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(ax+2,ay+2,16,16))
        ax,ay,doneb = sna1.moaw(ax,ay,sna2.snake,sna2.sx,sna2.sy)
        ax,ay,doneg = sna2.moaw(ax,ay,sna1.snake,sna1.sx,sna1.sy)
        if doneb:
            if doneg:
                if len(sna1.snake)>len(sna2.snake):
                    win = 'green'
                    lenn = len(sna1.snake)-1
                elif len(sna1.snake)<len(sna2.snake):
                    win = 'blue'
                    lenn = len(sna2.snake)-1
                else:
                    win = 'draw'
                    lenn = 0
            else:
                win = 'blue'
                lenn = len(sna2.snake)-1
        else:
            if doneg:
                win = 'green'
                lenn = len(sna1.snake)-1
        write(380,30,str(len(sna1.snake)-1),(0,255,0),30)
        write(420,30,str(len(sna2.snake)-1),(0,0,255),30)
        if win!='non':
            done = True
            time.sleep(0.5)
        pygame.display.flip()
        clock.tick(60)
    screen.fill((255,255,255))
    if win == 'blue':
        write(400,400,(win+' wins'),(0,0,255),180)
        pygame.display.update()
        time.sleep(1.5)
        return 'b',lenn
    elif win == 'green':
        write(400,400,(win+' wins'),(0,255,0),180)
        pygame.display.update()
        time.sleep(1.5)
        return 'g',lenn
    else:
         write(400,400,(win),(0,200,200),200)
         pygame.display.flip()
         time.sleep(1.5)
         return 'r',lenn

blue_s = 0
green_s = 0
while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True   
    screen.fill((20,100,0))
    write(400,200,'SNAKE',(100,50,50),200)
    pygame.draw.rect(screen,(50,100,150),pygame.Rect(200,380,400,240))
    mx = pygame.mouse.get_pos()
    if mx[0]>200 and mx[0]<600 and mx[1]>380 and mx[1]<620:
        pygame.draw.rect(screen,(50,100,200),pygame.Rect(200,380,400,240))
        if pygame.mouse.get_pressed()[0]:
            t,lenn = game()
            if t == 'g':
                green_s+=lenn
            elif t == 'b':
                blue_s+=lenn
    write(400,500,'PLAY',(100,50,50),150)
    write(370,710,str(blue_s),(0,0,255),60)
    write(430,710,str(green_s),(0,255,0),60)
    pygame.display.flip()

# pb = [(100, 20), (80, 20), (60, 20), (60, 40), (60, 60), (60, 80), (60, 100), (60, 120), (60, 140), (60, 160), (60, 180), (60, 200), (60, 220), (60, 240), (60, 260), (60, 280), (60, 300), (60, 320), (60, 340), (60, 360), (60, 380), (60, 400), (40, 400), (20, 400), (800, 400), (780, 400), (760, 400), (740, 400), (720, 400), (700, 400), (680, 400), (660, 400), (640, 400), (620, 400), (600, 400), (580, 400), (560, 400), (540, 400), (540, 380), (540, 360), (540, 340), (540, 320), (520, 320), (500, 320), (480, 320), (460, 320), (440, 320), (420, 320), (400, 320), (380, 320), (360, 320), (340, 320), (320, 320), (300, 320), (300, 300), (300, 280), (300, 260), (300, 240), (300, 220), (300, 200), (300, 180), (300, 160), (300, 140), (300, 120), (280, 120), (260, 120), (240, 120), (240, 140), (240, 160), (240, 180), (240, 200), (240, 220), (240, 240), (240, 260), (220, 260), (200, 260), (180, 260), (160, 260), (140, 260), (140, 240), (140, 220), (140, 200), (140, 180), (140, 160), (140, 140), (140, 120), (140, 100), (140, 80), (140, 60), (140, 40), (140, 20), (140, 0), (120, 0), (100, 0), (100, 20), (100, 40), (100, 60), (100, 80), (100, 100), (100, 120), (100, 140), (100, 160), (100, 180), (100, 200), (100, 220), (100, 240), (100, 260), (100, 280), (100, 300), (100, 320), (100, 340), (100, 360), (100, 380), (120, 380), (140, 380), (160, 380), (180, 380), (200, 380), (220, 380), (240, 380), (260, 380), (280, 380), (300, 380), (300, 400), (300, 420), (300, 440), (300, 460), (300, 480), (300, 500), (300, 520), (300, 540), (300, 560), (300, 580), (320, 580), (340, 580), (360, 580), (380, 580), (400, 580), (420, 580), (440, 580), (460, 580), (480, 580), (500, 580), (520, 580), (540, 580), (560, 580), (580, 580), (600, 580), (620, 580), (640, 580), (660, 580), (680, 580), (700, 580), (700, 600), (700, 620), (680, 620), (660, 620), (640, 620), (620, 620), (600, 620), (580, 620), (560, 620), (540, 620), (520, 620), (500, 620), (480, 620), (460, 620), (440, 620), (420, 620), (400, 620), (380, 620), (360, 620), (340, 620), (320, 620), (300, 620), (280, 620), (260, 620), (240, 620), (220, 620), (200, 620), (180, 620), (160, 620), (140, 620), (120, 620), (100, 620), (80, 620), (60, 620), (60, 600), (60, 580), (60, 560), (60, 540), (60, 520), (40, 520), (20, 520), (20, 540), (20, 560), (20, 580), (20, 600), (20, 620), (20, 640), (20, 660), (20, 680), (20, 700), (20, 720), (20, 740), (40, 740), (60, 740), (80, 740), (100, 740)]       
# len = 209

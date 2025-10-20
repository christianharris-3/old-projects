import pygame,math,time,random,numpy
pygame.init()
screen = pygame.display.set_mode((800, 800),pygame.RESIZABLE)
faces = [pygame.image.load('sick_snake.png').convert(),pygame.image.load('confused_snake.png').convert(),pygame.image.load('angry_snake.png').convert(),pygame.image.load('disgusted_snake.png').convert()]
#blue = pygame.image.load('confused_face.png').convert()
#green = pygame.image.load('angry_snake.png').convert()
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
    def moaw(self,apples,other,block_w,block_h):
        done = False
        pres = pygame.key.get_pressed()
        b_presses = [[pygame.K_w,pygame.K_s,pygame.K_a,pygame.K_d],[pygame.K_t,pygame.K_g,pygame.K_f,pygame.K_h],[pygame.K_i,pygame.K_k,pygame.K_j,pygame.K_l],[pygame.K_UP,pygame.K_DOWN,pygame.K_LEFT,pygame.K_RIGHT]]
        if pres[b_presses[self.snum][0]] and self.pdi != 'DOWN':self.di = 'UP'
        elif pres[b_presses[self.snum][1]] and self.pdi != 'UP':self.di = 'DOWN'
        elif pres[b_presses[self.snum][2]] and self.pdi != 'RIGHT':self.di = 'LEFT'
        elif pres[b_presses[self.snum][3]] and self.pdi != 'LEFT':self.di = 'RIGHT'
        
        if self.sx%20 == 0 and self.sy%20 == 0:
            if [round(self.sx/20),round(self.sy/20)] in apples:
                del apples[apples.index([round(self.sx/20),round(self.sy/20)])]
                new = [random.randint(0,block_w-1),random.randint(0,block_h-1)]
                all_snakes = [[other[b].snake[a][0],other[b].snake[a][1]] for b in range(0,len(other)) for a in range(0,len(other[b].snake))]
                while new in apples or new in all_snakes:
                    new = [random.randint(0,block_w-1),random.randint(0,block_h-1)]
                apples.append(new)
            else:
                del self.snake[-1]
            for a in range(len(other)):
                if other[a].col != self.col:
                    if ((self.sx,self.sy) in self.snake) or (((self.sx,self.sy) in other[a].snake) and not(((self.sx,self.sy) == (other[a].sx,other[a].sy)) or (((self.sx,self.sy) == other[a].snake[0]) and self.snake[0] == (other[a].sx,other[a].sy)))) or ((len(self.snake)<len(other[a].snake)) and ((self.sx,self.sy) == (other[a].sx,other[a].sy) or ((self.sx,self.sy) == other[a].snake[0]) and (self.snake[0] == (other[a].sx,other[a].sy)))):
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
            if self.sx >= block_w*20:
                self.sx = -20
            elif self.sx < 0:
                self.sx = block_w*20
            if self.sy >= block_h*20:
                self.sy = -20
            elif self.sy < 0:
                self.sy = block_h*20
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
        screen.blit(faces[self.snum],(self.sx+1,self.sy+1))
        self.sy+=self.yc
        self.sx+=self.xc
        self.itera+=2
        return apples,done

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
        
def game(players,min_apples,screen):
    done = False
    block_w,block_h = round((screen.get_width()-10)/20),round((screen.get_height()-10)/20)
    screen = pygame.display.set_mode((block_w*20,block_h*20))
    apples = [[random.randint(0,block_w-1),random.randint(0,block_h-1)] for q in range(min_apples)]
    colss = ['green','blue','red','grey','nobody']
    cols = [(0,100,0),(0,0,255),(255,0,0),(155,155,155),(0,0,0)]
    snas = []
    for a in range(players):
        snas.append(snake(cols[a],a*100+100,400,a))
    itera = 0
    win = 'non'
    while win == 'non':
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = False

        screen.fill((0, 0, 0))
        for b in range(block_h):
            for a in range(block_w):
                pygame.draw.rect(screen,(30,30,30),pygame.Rect(a*20+1,b*20+1,18,18))
        for a in apples:
            pygame.draw.rect(screen,(255,0,0),pygame.Rect(a[0]*20+2,a[1]*20+2,16,16))
        kill_list = []
        for a in range(len(snas)):     
            apples,kill = snas[a].moaw(apples,snas,block_w,block_h)
            if kill:
                kill_list.append(snas[a].snum)
                
        for a in kill_list:
            for i in range(len(snas)):
                if snas[i].snum == a:
                    del snas[i]
                    break
        for a in range(len(snas)):
            write((340+(a*40))*screen.get_width()/800,30,str(len(snas[a].snake)-1),(0,255,0),30)

        if len(snas)==1:
            done = True
            win = snas[0].snum
        elif len(snas)==0:
            done = True
            win = 4
        pygame.display.flip()
        clock.tick(60)
    screen.fill((255,255,255))
    write(screen.get_width()/2,screen.get_height()/2,(str(colss[win])+' wins'),cols[win],round(180*screen.get_width()/800))
    pygame.display.update()
    time.sleep(1.5)
    if len(snas) == 1:
        return win,len(snas[0].snake),apples
    else:
        return win,0,apples

cols = [(0,100,0),(0,0,255),(255,0,0),(155,155,155)]
scores = [0,0,0,0,0]
wid = screen.get_width()
hei = screen.get_height()
players = 2
min_apples = 20
while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
            wid = screen.get_width()
            hei = screen.get_height()
    screen.fill((255,255,255))
    write(wid/2,200*hei/800,'SNAKE',(255,50,50),round(200*hei/800))
    pygame.draw.rect(screen,(50,100,150),pygame.Rect(200*wid/800,380*hei/800,400*wid/800,240*hei/800))
    mx = pygame.mouse.get_pos()
    if mx[0]>200*wid/800 and mx[0]<600*wid/800 and mx[1]>380*hei/800 and mx[1]<620*hei/800:
        pygame.draw.rect(screen,(50,100,200),pygame.Rect(200*wid/800,380*hei/800,400*wid/800,240*hei/800))
        if pygame.mouse.get_pressed()[0]:
            t,lenn,apples = game(players,min_apples,screen)
            screen = pygame.display.set_mode((screen.get_width(),screen.get_width()),pygame.RESIZABLE)
            scores[t]+=lenn
    write(wid/2,500*hei/800,'PLAY',(100,50,50),round(150*hei/800))
    for a in range(4):
        write((310+60*a)*wid/800,710*hei/800,str(scores[a]),cols[a],60)
    pygame.display.flip()

# pb = [(100, 20), (80, 20), (60, 20), (60, 40), (60, 60), (60, 80), (60, 100), (60, 120), (60, 140), (60, 160), (60, 180), (60, 200), (60, 220), (60, 240), (60, 260), (60, 280), (60, 300), (60, 320), (60, 340), (60, 360), (60, 380), (60, 400), (40, 400), (20, 400), (800, 400), (780, 400), (760, 400), (740, 400), (720, 400), (700, 400), (680, 400), (660, 400), (640, 400), (620, 400), (600, 400), (580, 400), (560, 400), (540, 400), (540, 380), (540, 360), (540, 340), (540, 320), (520, 320), (500, 320), (480, 320), (460, 320), (440, 320), (420, 320), (400, 320), (380, 320), (360, 320), (340, 320), (320, 320), (300, 320), (300, 300), (300, 280), (300, 260), (300, 240), (300, 220), (300, 200), (300, 180), (300, 160), (300, 140), (300, 120), (280, 120), (260, 120), (240, 120), (240, 140), (240, 160), (240, 180), (240, 200), (240, 220), (240, 240), (240, 260), (220, 260), (200, 260), (180, 260), (160, 260), (140, 260), (140, 240), (140, 220), (140, 200), (140, 180), (140, 160), (140, 140), (140, 120), (140, 100), (140, 80), (140, 60), (140, 40), (140, 20), (140, 0), (120, 0), (100, 0), (100, 20), (100, 40), (100, 60), (100, 80), (100, 100), (100, 120), (100, 140), (100, 160), (100, 180), (100, 200), (100, 220), (100, 240), (100, 260), (100, 280), (100, 300), (100, 320), (100, 340), (100, 360), (100, 380), (120, 380), (140, 380), (160, 380), (180, 380), (200, 380), (220, 380), (240, 380), (260, 380), (280, 380), (300, 380), (300, 400), (300, 420), (300, 440), (300, 460), (300, 480), (300, 500), (300, 520), (300, 540), (300, 560), (300, 580), (320, 580), (340, 580), (360, 580), (380, 580), (400, 580), (420, 580), (440, 580), (460, 580), (480, 580), (500, 580), (520, 580), (540, 580), (560, 580), (580, 580), (600, 580), (620, 580), (640, 580), (660, 580), (680, 580), (700, 580), (700, 600), (700, 620), (680, 620), (660, 620), (640, 620), (620, 620), (600, 620), (580, 620), (560, 620), (540, 620), (520, 620), (500, 620), (480, 620), (460, 620), (440, 620), (420, 620), (400, 620), (380, 620), (360, 620), (340, 620), (320, 620), (300, 620), (280, 620), (260, 620), (240, 620), (220, 620), (200, 620), (180, 620), (160, 620), (140, 620), (120, 620), (100, 620), (80, 620), (60, 620), (60, 600), (60, 580), (60, 560), (60, 540), (60, 520), (40, 520), (20, 520), (20, 540), (20, 560), (20, 580), (20, 600), (20, 620), (20, 640), (20, 660), (20, 680), (20, 700), (20, 720), (20, 740), (40, 740), (60, 740), (80, 740), (100, 740)]       
# len = 209

import pygame,math,random,time
pygame.init()
screen_height = 1000
screen = pygame.display.set_mode((750, screen_height))
done = False
clock = pygame.time.Clock()
images = [pygame.image.load('dlock1_img.png').convert(),pygame.image.load('dlock2_img.png').convert(),pygame.image.load('dlock3_img.png').convert(),pygame.image.load('dlock4_img.png').convert(),pygame.image.load('dlock5_img.png').convert(),pygame.image.load('dlock6_img.png').convert(),pygame.image.load('dlock7_img.png').convert()]

def text_objects(text, font,t):
    if t == 0:
        textSurface = font.render(text, True, (0,0,255))
    else:
        textSurface = font.render(text, True, (50,200,200))
    return textSurface, textSurface.get_rect()

def write(x,y,text,t):
    if t == 0:
        largeText = pygame.font.Font('freesansbold.ttf',40)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',80)
    TextSurf, TextRect = text_objects(text, largeText,t)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class block:
    def __init__(self,x,y,r):
        self.x = x
        self.y = y
        self.r = r
        self.t = random.randint(0,6)
        self.cords = []
        self.moving = 0
        self.movement = 15
    def update(self):
        self.cords = 0
        if self.t == 0:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+50,self.y+50),(self.x+100,self.y+50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x-50,self.y+50),(self.x-50,self.y+100)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-50,self.y-50),(self.x-100,self.y-50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x+50,self.y-50),(self.x+50,self.y-100)]         
        elif self.t == 1:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+100,self.y),(self.x+100,self.y+50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x,self.y+100),(self.x-50,self.y+100)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-100,self.y),(self.x-100,self.y-50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x,self.y-100),(self.x+50,self.y-100)]
        elif self.t == 2:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+100,self.y),(self.x+100,self.y-50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x,self.y+100),(self.x+50,self.y+100)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-100,self.y),(self.x-100,self.y+50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x,self.y-100),(self.x-50,self.y-100)]
        elif self.t == 3:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+50,self.y-50),(self.x+100,self.y-50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x+50,self.y+50),(self.x+50,self.y+100)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-50,self.y+50),(self.x-100,self.y+50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x-50,self.y-50),(self.x-50,self.y-100)]  
        elif self.t == 4:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+100,self.y),(self.x+150,self.y)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x,self.y+100),(self.x,self.y+150)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-100,self.y),(self.x-150,self.y)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x,self.y-100),(self.x,self.y-150)]
        elif self.t == 5:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+50,self.y+50),(self.x,self.y+50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x-50,self.y+50),(self.x-50,self.y)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-50,self.y-50),(self.x,self.y-50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x+50,self.y-50),(self.x+50,self.y)] 
        elif self.t == 6:
            if self.r == 0:
                self.cords = [(self.x,self.y),(self.x+50,self.y),(self.x+50,self.y+50),(self.x+50,self.y-50)]
            elif self.r == 90:
                self.cords = [(self.x,self.y),(self.x,self.y+50),(self.x-50,self.y+50),(self.x+50,self.y+50)]
            elif self.r == 180:
                self.cords = [(self.x,self.y),(self.x-50,self.y),(self.x-50,self.y-50),(self.x-50,self.y+50)]
            elif self.r == 270:
                self.cords = [(self.x,self.y),(self.x,self.y-50),(self.x+50,self.y-50),(self.x-50,self.y-50)]  

    def draw(self):
        self.update()
        for a in self.cords:
            screen.blit(images[self.t],a)
    
    def move(self,b,grid,score,next_blocks):
        self.update()
        newgrid = grid
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_g] and not b:
            self.r-=90
            if self.r == -90:
                self.r=270
            elif self.r == 360:
                self.r = 0
            self.update()
            for a in self.cords:
                if round(a[1]/50)>-1 and round(a[0]/50)<10 and round(a[0]/50)>-1:
                    if grid[round(a[1]/50)][round(a[0]/50)] != 0:
                        self.r+=90
                        break
                else:
                    self.r+=90
                    break
            if self.r == -90:
                self.r=270
            elif self.r == 360:
                self.r = 0
            self.update()
            b = True
        if (pressed[pygame.K_h] or pressed[pygame.K_UP]) and not b:
            self.r+=90
            if self.r == -90:
                self.r=270
            elif self.r == 360:
                self.r = 0
            self.update()
            for a in self.cords:
                if round(a[1]/50)>-1 and round(a[0]/50)<10 and round(a[0]/50)>-1:
                    if grid[round(a[1]/50)][round(a[0]/50)] != 0:
                        self.r-=90
                        break
                else:
                    self.r-=90
                    break
            if self.r == -90:
                self.r=270
            elif self.r == 360:
                self.r = 0
            self.update()
            b = True
        if (pressed[pygame.K_DOWN] or pressed[pygame.K_s]) and not b:
            if self.movement == 15:
                self.movement = 1
            else:
                self.movement = 15
            self.moving = 0
            b = True
        if (pressed[pygame.K_RIGHT] or pressed[pygame.K_d]) and self.x<450 and self.cords[1][0]<450 and self.cords[2][0]<450 and self.cords[3][0]<450 and not b:
            self.x+=50
            self.update()
            for a in self.cords:
                if grid[round(a[1]/50)][round(a[0]/50)] != 0:
                    self.x-=50
                    break
            self.update()
            b = True
        if (pressed[pygame.K_LEFT] or pressed[pygame.K_a]) and self.x>0 and self.cords[1][0]>0 and self.cords[2][0]>0 and self.cords[3][0]>0 and not b:
            self.x-=50
            self.update()
            for a in self.cords:
                if grid[round(a[1]/50)][round(a[0]/50)] != 0:
                    self.x+=50
                    break
            self.update()
            b = True
        self.moving+=1
        if self.moving==self.movement:
            self.moving = 0
            self.y+=50
            self.update()
        up = False
        self.update()
        for a in self.cords:
            if a[1]>screen_height-50:
                up = True
                break
            self.update()
            if a[1]<screen_height:
                if grid[round(a[1]/50)][round(a[0]/50)] != 0:
                    up = True
                    break
            else:
                up = True
                break
        if up:
            blocks.append(next_blocks[0])
            next_blocks.remove(blocks[len(blocks)-1])
            if blocks[-1].t == 2 or blocks[-1].t == 3 or blocks[-1].t == 6:
                blocks[-1].y = 50
            else:
                blocks[-1].y = 0
            blocks[-1].x = 250
            blocks[-1].r = 0
            u = 25
            next_blocks.append(block(525,0,0))
            for q in range(4):
                if next_blocks[q].t == 6 or next_blocks[q].t == 2 or next_blocks[q].t == 3:
                    u+=50
                next_blocks[q].y = u
                if next_blocks[q].t == 4:
                    u-=50
                u+=125
            newgrid = []
            for y in range(20):
                newgrid.append([])
                for x in range(10):
                    thing = 0
                    for a in self.cords:
                        if (round(a[1]/50)-1) == y and round(a[0]/50) == x:
                            newgrid[-1].append(self.t+1)
                            break
                        else:
                            thing+=1
                    if thing == 4:
                        newgrid[-1].append(grid[y][x])
            score+=10
        self.update()
        return b,blocks,newgrid,score,next_blocks

class partical:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.xc = random.randint(-10,10)
        self.yc = random.randint(-15,5)
    def moaw(self):
        self.x+=self.xc
        self.y+=self.yc
        self.yc+=1
        if self.xc>0:
            self.xc-=1
        elif self.xc<0:
            self.xc+=1
        pygame.draw.circle(screen,(150,150,150),(self.x,self.y),3)
        if self.y<1000:
            return False
        else:
            return True

blocks = []
blocks.append(block(250,0,0))
grid = []
button_down = False
hold = 0
for y in range(20):
    grid.append([])
    for x in range(10):
        grid[y].append(0)
score = 0
next_blocks = [block(525,75,0),block(525,300,0),block(525,525,0),block(525,850,0)]
u = 25
for q in range(4):
    if next_blocks[q].t == 6 or next_blocks[q].t == 2 or next_blocks[q].t == 3:
        u+=50
    next_blocks[q].y = u
    if next_blocks[q].t == 4:
        u-=50
    u+=125
tick = False
tetriss = 0
particals = []
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0, 0, 0))
    button_down,blocks,grid,score,next_blocks = blocks[len(blocks)-1].move(button_down,grid,score,next_blocks)
    blocks[len(blocks)-1].draw()

    yi=0
    tetris = 0
    for y in range(len(grid)):
        line = 0
        for x in grid[y]:
            if x == 0:
                line+=1
        if line<1:
            for a in range(yi,0,-1):
                grid[a] = grid[a-1]
            score+=100+tetris
            tetris+=50
            for i in range(100):
                particals.append(partical(random.randint(0,500),random.randint(yi*50,yi*50+50)))

        yi+=1
    if tetris==200:
        tetriss = time.time()
        for i in range(100):
            particals.append(partical(random.randint(100,400),random.randint(450,550)))
    if time.time()-tetriss<1.5:
        write(250,500,'TETRIS!',1)
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != 0:
                screen.blit(images[grid[y][x]-1],(x*50,y*50))
        
    if len(blocks)>2:
        del blocks[0]
        if tick:
            done = True
        tick = True
    else:
        tick = False
    kill = True
    for p in particals:
        kill = p.moaw()
    if kill:
        particals = []
    pygame.draw.rect(screen,(100,100,100),pygame.Rect(500,0,300,1000))
    for y in next_blocks:
        y.draw()
    pygame.draw.rect(screen,(50,50,50),pygame.Rect(500,screen_height-250,300,300))
    write(625,screen_height-220,'hold',0)
    pre = pygame.key.get_pressed()
    if pre[pygame.K_SPACE] and not button_down:
        if hold == 0:
            hold = blocks[-1]
            blocks.append(next_blocks[0])
            next_blocks.remove(blocks[len(blocks)-1])
            blocks[-1].y = 0
            blocks[-1].x = 250
            blocks[-1].r = 90
            u = 25
            next_blocks.append(block(525,0,0))
            for q in range(4):
                if next_blocks[q].t == 6 or next_blocks[q].t == 2 or next_blocks[q].t == 3:
                    u+=50
                next_blocks[q].y = u
                if next_blocks[q].t == 4:
                    u-=50
                u+=125
        else:
            temp = hold
            hold = blocks[-1]
            blocks[-1] = temp
            blocks[-1].x = hold.x
            blocks[-1].y = hold.y
            blocks[-1].update()
            for a in blocks[-1].cords:
                if a[0]>450 or a[0]<0 or a[1]<0:
                    temp = hold
                    hold = blocks[-1]
                    blocks[-1] = temp
                    blocks[-1].x = hold.x
                    blocks[-1].y = hold.y
                    blocks[-1].update()
                    break
        button_down = True
    if not(pre[pygame.K_UP] or pre[pygame.K_DOWN] or pre[pygame.K_LEFT] or pre[pygame.K_RIGHT] or pre[pygame.K_SPACE]or pre[pygame.K_a] or pre[pygame.K_s] or pre[pygame.K_d] or pre[pygame.K_g] or pre[pygame.K_s]):
        button_down = False
    if hold != 0:
        tempx = hold.x
        tempy = hold.y
        tempr = hold.r
        hold.r = 0
        hold.x = 550
        hold.y = screen_height-150
        hold.draw()
        hold.x = tempx
        hold.y = tempy
    write(625,screen_height-30,str(score),0)
    pygame.display.flip()
    clock.tick(30)
write(250,400,'You Loose',0)
print(score)

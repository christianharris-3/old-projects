import pygame, random, time, pickle

pygame.init()
screen = pygame.display.set_mode((1000, 700))
clock = pygame.time.Clock()
done = False
moves = ['U',"U'",'U2','R',"R'",'R2','L',"L'",'L2','F',"F'",'F2','D',"D'",'D2','B',"B'",'B2']


##########################
####### DADS CODE ########
##########################

class Cubenet:
    def __init__(self, x, y, scramble, ratio):
        self.x = x
        self.y = y
        self.scramble = scramble
        self.ratio = ratio
        self.yellow = [0,0,0,0,0,0,0,0,0]
        self.orange = [1,1,1,1,1,1,1,1,1]
        self.white = [2,2,2,2,2,2,2,2,2]
        self.green = [3,3,3,3,3,3,3,3,3]
        self.blue = [4,4,4,4,4,4,4,4,4]
        self.red = [5,5,5,5,5,5,5,5,5]
        self.cube = [self.yellow, self.orange, self.white, self.green, self.blue, self.red]

        self.yellow = (255,152,0)
        self.orange = (255,127,39)
        self.white = (255,255,255)
        self.green = (0,255,0)
        self.blue = (0,0,255)
        self.red = (255,0,0)

        self.colors = [self.yellow, self.orange, self.white, self.green, self.blue, self.red]

    def r(self, temp):
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = (i*3) + 2
            spam[3][spot] = temp[0][spot]
            spam[2][spot] = temp[3][spot]
            spam[0][spot] = temp[4][(2-i)*3]
            spam[4][(2-i)*3] = temp[2][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[5][sides[i+2]] = temp[5][sides[i]]
        return spam

    def r2(self, temp):
        return self.r(self.r(temp))

    def r_(self, temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = (i*3) + 2
            spam[3][spot] = temp[2][spot]
            spam[2][spot] = temp[4][(2-i)*3]
            spam[0][spot] = temp[3][spot]
            spam[4][(2-i)*3] = temp[0][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[5][sides[i]] = temp[5][sides[i+2]]
        return spam


    def l(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = (i*3)
            spam[2][spot] = temp[4][(2-i)*3+2]
            spam[3][spot] = temp[2][spot]
            spam[0][spot] = temp[3][spot]
            spam[4][(2-i)*3+2] = temp[0][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[1][sides[i+2]] = temp[1][sides[i]]
        return spam

    def l2(self,temp):
        return self.l(self.l(temp))

    def l_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = (i*3)
            spam[4][(2-i)*3+2] = temp[2][spot]
            spam[2][spot] = temp[3][spot]
            spam[3][spot] = temp[0][spot]
            spam[0][spot] = temp[4][(2-i)*3+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[1][sides[i]] = temp[1][sides[i+2]]
        return spam

    def u(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = i
            spam[1][spot] = temp[3][spot]
            spam[4][spot] = temp[1][spot]
            spam[5][spot] = temp[4][spot]
            spam[3][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[2][sides[i+2]] = temp[2][sides[i]]
        return spam

    def u2(self,temp):
        return self.u(self.u(temp))

    def u_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = i
            spam[5][spot] = temp[3][spot]
            spam[3][spot] = temp[1][spot]
            spam[1][spot] = temp[4][spot]
            spam[4][spot] = temp[5][spot]

        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[2][sides[i]] = temp[2][sides[i+2]]
        return spam

    def d(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = i+6
            spam[5][spot] = temp[3][spot]
            spam[3][spot] = temp[1][spot]
            spam[1][spot] = temp[4][spot]
            spam[4][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[0][sides[i+2]] = temp[0][sides[i]]
        return spam

    def d2(self,temp):
        return self.d(self.d(temp))

    def d_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spot = i+6
            spam[1][spot] = temp[3][spot]
            spam[4][spot] = temp[1][spot]
            spam[5][spot] = temp[4][spot]
            spam[3][spot] = temp[5][spot]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[0][sides[i]] = temp[0][sides[i+2]]
        return spam

    def f(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spam[5][i*3] = temp[2][i+6]
            spam[1][(i*3)+2] = temp[0][i]
            spam[2][8-i] = temp[1][(i*3)+2]
            spam[0][2-i] = temp[5][i*3]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[3][sides[i+2]] = temp[3][sides[i]]
        return spam

    def f2(self,temp):
        return self.f(self.f(temp))

    def f_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spam[1][(i*3)+2] = temp[2][8-i]
            spam[5][i*3] = temp[0][2-i]
            spam[2][i+6] = temp[5][i*3]
            spam[0][i] = temp[1][(i*3)+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[3][sides[i]] = temp[3][sides[i+2]]
        return spam

    def b(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spam[5][(i*3)+2] = temp[0][8-i]
            spam[1][i*3] = temp[2][2-i]
            spam[2][i] = temp[5][(i*3)+2]
            spam[0][i+6] = temp[1][i*3]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[4][sides[i+2]] = temp[4][sides[i]]
        return spam

    def b2(self,temp):
        return self.b(self.b(temp))

    def b_(self,temp):
        ## Make a copy
        spam=[]
        for i in range(len(temp)):
            spam.append(temp[i].copy())
            spam[i] = temp[i].copy()        
        for i in range(3):
            spam[1][i*3] = temp[0][i+6]
            spam[5][(i*3)+2] = temp[2][i]
            spam[2][2-i] = temp[1][i*3]
            spam[0][8-i] = temp[5][(i*3)+2]
        sides = [0,1,2,5,8,7,6,3,0,1]
        for i in range(len(sides)-2):
            spam[4][sides[i]] = temp[4][sides[i+2]]
        return spam


    def draw(self, temp):
        x = self.x
        y = self.y
        ss = self.ratio
        ff = int(ss/10)
        color = (255,255,255)
        pos = [[3,6], [0,3], [3,0], [3,3], [9,3], [6,3]]
        for i in range(6):
            for j in range(3):
                for k in range(3):
                    pygame.draw.rect(screen, self.colors[temp[i][(j*3)+k]], ( x+((ss+ff)*pos[i][0])+((ss+ff)*k), y+((ss+ff)*pos[i][1])+((ss+ff)*j), ss, ss) )
        

def cube_net_draw(moves):
    net_cube = Cubenet(150,400,moves,28)
    for i in range(len(moves)):
        if moves[i] == 0: net_cube.cube = net_cube.u(net_cube.cube)
        elif moves[i] == 1: net_cube.cube = net_cube.u_(net_cube.cube)
        elif moves[i] == 2: net_cube.cube = net_cube.u2(net_cube.cube)
        elif moves[i] == 3: net_cube.cube = net_cube.r(net_cube.cube)
        elif moves[i] == 4: net_cube.cube = net_cube.r_(net_cube.cube)
        elif moves[i] == 5: net_cube.cube = net_cube.r2(net_cube.cube)
        elif moves[i] == 6: net_cube.cube = net_cube.l(net_cube.cube)
        elif moves[i] == 7: net_cube.cube = net_cube.l_(net_cube.cube)
        elif moves[i] == 8: net_cube.cube = net_cube.l2(net_cube.cube)
        elif moves[i] == 9: net_cube.cube = net_cube.f(net_cube.cube)
        elif moves[i] == 10: net_cube.cube = net_cube.f_(net_cube.cube)
        elif moves[i] == 11: net_cube.cube = net_cube.f2(net_cube.cube)
        elif moves[i] == 12: net_cube.cube = net_cube.d(net_cube.cube)
        elif moves[i] == 13: net_cube.cube = net_cube.d_(net_cube.cube)
        elif moves[i] == 14: net_cube.cube = net_cube.d2(net_cube.cube)
        elif moves[i] == 15: net_cube.cube = net_cube.b(net_cube.cube)
        elif moves[i] == 16: net_cube.cube = net_cube.b_(net_cube.cube)
        elif moves[i] == 17: net_cube.cube = net_cube.b2(net_cube.cube)
    return net_cube.cube,net_cube








##########################
######## MY CODE #########        
##########################


        
def text_objects(text, font,col):
    if col == 0:
        textSurface = font.render(text, True, (150,200,0))
    elif col == 1:
        textSurface = font.render(text, True, (200,0,100))
    elif col == 2:
        textSurface = font.render(text, True, (200,200,200))
    elif col == 3:
        textSurface = font.render(text, True, (200,200,200))
    elif col == 4:
        textSurface = font.render(text, True, (0,0,255))
    return textSurface, textSurface.get_rect()

def write(x,y,text,col):
    if col == 2:
        largeText = pygame.font.Font( 'freesansbold.ttf',30)
    elif col == 3:
        largeText = pygame.font.Font('freesansbold.ttf',150)
    elif col == 4:
        largeText = pygame.font.Font('freesansbold.ttf',150)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',20)
    TextSurf, TextRect = text_objects(text, largeText,col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)


def change_cube(go,buttons,cube,solved):
    mx = pygame.mouse.get_pos()
    pre = pygame.mouse.get_pressed()
    if buttons:
        pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,80,140,200))
        pygame.draw.rect(screen, (150,150,150), pygame.Rect(633,80,134,197))
        pygame.draw.line(screen, (250,250,250), (632,120), (768,120),3)
        pygame.draw.line(screen, (250,250,250), (632,160), (768,160),3)
        pygame.draw.line(screen, (250,250,250), (632,200), (768,200),3)
        pygame.draw.line(screen, (250,250,250), (632,240), (768,240),3)
        write(700,100,('2X2'),1)
        write(700,140,('3X3'),1)
        write(700,180,('4X4'),1)
        write(700,220,('5X5'),1)
        write(700,260,('Somin'),1)
        
        if 630<mx[0] and 770>mx[0] and 80<mx[1] and 120>mx[1]:
            if pre[0] and go:
                buttons = False
                pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
                pygame.draw.rect(screen, (80,80,80), pygame.Rect(633,43,134,34)) 
                write(700,60,('Cube Type'),0)
                return buttons,go,2,True
            else:
                pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,80,134,39)) 
                write(700,100,('2X2'),1)
                
        if 630<mx[0] and 770>mx[0] and 120<mx[1] and 160>mx[1]:
            if pre[0] and go:
                buttons = False
                pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
                pygame.draw.rect(screen, (80,80,80), pygame.Rect(633,43,134,34)) 
                write(700,100,('Cube Type'),0)
                return buttons,go,3,True
            else:
                pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,120,134,39)) 
                write(700,140,('3X3'),1)

        if 630<mx[0] and 770>mx[0] and 160<mx[1] and 200>mx[1]:
            if pre[0] and go:
                buttons = False
                pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
                pygame.draw.rect(screen, (80,80,80), pygame.Rect(633,43,134,34)) 
                write(700,60,('Cube Type'),0)
                return buttons,go,4,True
            else:
                pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,160,134,39)) 
                write(700,180,('4X4'),1)

        if 630<mx[0] and 770>mx[0] and 200<mx[1] and 240>mx[1]:
            if pre[0] and go:
                buttons = False
                pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
                pygame.draw.rect(screen, (80,80,80), pygame.Rect(633,43,134,34)) 
                write(700,60,('Cube Type'),0)
                return buttons,go,5,True
            else:
                pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,200,134,39)) 
                write(700,220,('5X5'),1)
                
    if not pre[0]:
        go = True
    if 630<mx[0] and 770>mx[0] and 40<mx[1] and 80>mx[1]:
        if pre[0] and go:
            pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
            pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,43,134,46)) 
            write(700,60,('Cube Type'),0)
            if not buttons and go:
                go = False
                buttons = True
                return buttons,go,cube,solved
            else:
                buttons = False
                go = False
                return buttons,go,cube,solved
        else:
            pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
            pygame.draw.rect(screen, (120,120,120), pygame.Rect(633,43,134,34)) 
            write(700,60,('Cube Type'),0)
            return buttons,go,cube,solved
    else:
        pygame.draw.rect(screen, (250,250,250), pygame.Rect(630,40,140,40))
        pygame.draw.rect(screen, (80,80,80), pygame.Rect(633,43,134,34)) 
        write(700,60,('Cube Type'),0)
        return buttons, go,cube,solved

def calc_ao5(tims):
    ti = []
    for a in range(5):
        ti.append(float(tims[len(tims)-a-1]))
    ti.sort()
    del ti[4]
    del ti[0]
    return str(round(((ti[0]+ti[1]+ti[2])/3)*100)/100)

def calc_ao12(tims):
    ti = []
    for a in range(13):
        ti.append(float(tims[len(tims)-a-1]))
    ti.sort()
    del ti[11]
    del ti[0]
    return str(round((ti[0]+ti[1]+ti[2]+ti[3]+ti[4]+ti[5]+ti[6]+ti[7]+ti[8]+ti[9])/10*100)/100)

def calc_aotot(tims):
    ti = 0
    for a in range(len(tims)-1):
        ti += float(tims[a])
    return str(round(ti/len(tims)*100)/100)

def three():
    moves = ['U',"U'",'U2','R',"R'",'R2','L',"L'",'L2','F',"F'",'F2','D',"D'",'D2','B',"B'",'B2']
    scr = []
    scr_map = []
    s1 = moves[random.randint(0,len(moves)-1)]
    s2 = s1
    for i in range(20):
        m = moves[random.randint(0,len(moves)-1)]
        while m[0] == s1[0] or m[0] == s2[0]:
            m = moves[random.randint(0,len(moves)-1)]
        s2 = s1
        s1 = m
        scr.append(m)
    for i in range (20):
        flag = False
        x=-1
        while not flag:
            x+=1
            if scr[i] == moves[x]:
                flag = True  
        scr_map.append(x)
    return scr, scr_map


def two():
    moves = ['U',"U'",'U2','R',"R'",'R2','F',"F'",'F2']
    scr = []
    s = moves[random.randint(0,8)]
    for i in range (10):
        s1 = moves[random.randint(0,8)]
        while s1[0] == s[0]:
            s1 = moves[random.randint(0,8)]
        s = s1
        scr.append(s1)
    return scr

def times_display(cubes,pbs,scroll):
    pygame.draw.rect(screen, (250,250,250), pygame.Rect(0,60,140,740))
    pygame.draw.rect(screen, (80,80,80), pygame.Rect(3,63,134,734))
    pygame.draw.rect(screen, (250,250,250), pygame.Rect(140,60,140,140))
    pygame.draw.rect(screen, (80,80,80), pygame.Rect(140,63,137,134))
    pygame.draw.line(screen, (250,250,250),(0,100),(278,100),3)
    pygame.draw.line(screen, (250,250,250),(0,200),(138,200),3)
    write(210,82,'PBs',0)
    if cubes == 2:
        write(70,82,'2X2',0)
        write(210,122,('ao5: '+str(pbs[0])),0)
        write(210,152,('ao12: '+str(pbs[1])),0)
        write(210,182,('single: '+str(pbs[2])),0)
    elif cubes == 3:
        write(70,82,'3X3',0)
        write(210,122,('ao5: '+str(pbs[3])),0)
        write(210,152,('ao12: '+str(pbs[4])),0)
        write(210,182,('single: '+str(pbs[5])),0)
    elif cubes == 4:
        write(70,82,'4X4',0)
        write(210,122,('ao5: '+str(pbs[6])),0)
        write(210,152,('ao12: '+str(pbs[7])),0)
        write(210,182,('single: '+str(pbs[8])),0)
    elif cubes == 5:
        write(70,82,'5X5',0)
        write(210,122,('ao5: '+str(pbs[9])),0)
        write(210,152,('ao12: '+str(pbs[10])),0)
        write(210,182,('single: '+str(pbs[11])),0)
    else:
        pass
    if len(times[cubes-2])>4:
        write(70,122,('ao5: '+calc_ao5(times[cubes-2])),0)
    else:
        write(70,122,('ao5: ---'),0)
        
    if len(times[cubes-2])>11:
        write(70,152,('ao12: '+calc_ao12(times[cubes-2])),0)
    else:
        write(70,152,('ao12: ---'),0)
    if len (times[cubes-2])>0:
        write(70,182,('ao all: '+calc_aotot(times[cubes-2])),0)
    else:
        write(70,182,('ao all: ---'),0)
    z = 0
    for y in range(len(times[cubes-2]),0,-1):
        if (y*30)+170-scroll<700 and (y*30)+170-scroll>190:
            write(70,((y*30)+200-scroll),(times[cubes-2][z]),2)
            write(20,((y*30)+200-scroll),(str(z+1)+'.'),1)
        z+=1
        
def pb_calc(times):
    pbs = []
    p = 0
    p1 = 0
    for i in range(12):
        typ = 5
        if i%3 == 1:
            typ = 12
        elif i%3 == 2:
            typ = 1
        pb = 1024
        for z in range(len(times[p1])-typ):
            temp_times = []
            for x in range(typ):
                temp_times.append(times[p1][z+typ-x])
            if typ == 5:
                if float(pb)>float(calc_ao5(temp_times)):
                    pb = calc_ao5(temp_times)
            elif typ == 12:
                if float(pb)>float(calc_ao12(temp_times)):
                    pb = calc_ao12(temp_times)
            else:
                if float(pb)>float(temp_times[0]):
                    pb = temp_times[0]
        pbs.append(pb)
        p+=1
        if p == 3:
            p = 0
            p1+=1
    return pbs

    
c_go = False
c2_go = False
cube = 3
sd = True
solve = int(0)
go = False
solved = True
scramble = '1'
scramble2 = ''
tim = '0.00'
scroll = 0
    
pbs = []       
times = [[],[],[],[],[]]
fl = open('tw.txt','r')
for line in fl:
    times[0].append(line)
    xsx = ''
    for i in range(len(times[0][len(times[0])-1])-1):
        xsx = (xsx+times[0][len(times[0])-1][i])
    times[0][len(times[0])-1] = xsx
fl.close()
fl = open('thre.txt','r')
for line in fl:
    times[1].append(line)
    xsx = ''
    for i in range(len(times[1][len(times[1])-1])-1):
        xsx = (xsx+times[1][len(times[1])-1][i])
    times[1][len(times[1])-1] = xsx
fl.close()    
fl = open('fou.txt','r')
for line in fl:
    times[2].append(line)
    xsx = ''
    for i in range(len(times[2][len(times[2])-1])-1):
        xsx = (xsx+times[2][len(times[2])-1][i])
    times[2][len(times[2])-1] = xsx
fl.close()
fl = open('fiv.txt','r')
for line in fl:
    times[3].append(line)
    xsx = ''
    for i in range(len(times[3][len(times[3])-1])-1):
        xsx = (xsx+times[3][len(times[3])-1][i])
    times[3][len(times[3])-1] = xsx
fl.close()

pbs = (pb_calc(times))

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True      
    screen.fill((0,0,0))
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_UP]:
        scroll = 0 
    if pressed[pygame.K_DOWN]:
        scroll += 5
        if scroll>(len(times[cube-2])-1)*30:
            scroll = (len(times[cube-2])-1)*30
        if scroll<0:
            scroll = 0
    if solve == 0:
        write(700,350,tim,3)
        c2_go,c_go,cube,solved = change_cube(c_go,c2_go,cube,solved)
        if not c2_go:
            if solved == True:
                if cube == 2:
                    scramble2 = ''
                    scramble = two()
                elif cube == 3:
                    scramble,net_scramble = three()
                    net_cube_scramble,net_cube = cube_net_draw(net_scramble)
                else:
                    scramble = '1'
                solved = False
            if len(scramble) > 3:
                scrambl1 = ''
                if len(scramble) > 18:
                    scrambl2 = ''
                    for i in range(len(scramble)//2):
                        scrambl1 = (scrambl1+scramble[i]+' ')
                    for i in range(len(scramble)//2):
                        scrambl2 = (scrambl2+scramble[i+len(scramble)//2]+' ')
                    write(700,120,(scrambl1),2)
                    write(700,150,(scrambl2),2)
                    net_cube.draw(net_cube_scramble)
                else:
                    for i in range(len(scramble)):
                        scrambl1 = str(scrambl1+scramble[i]+' ')
                    write(700,120,(scrambl1),2)
        times_display(cube,pbs,scroll)
                
    space = pygame.key.get_pressed()[pygame.K_SPACE]           
    if space == 0:   
        go = True
            
    if space == 1 and go:
        go = False
        if solve == 0:
            x = time.time()
            while pygame.key.get_pressed()[pygame.K_SPACE] == 1:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        done = True
                screen.fill((0,0,0))
                write(700,350,tim,4)
                tim = '0.00'
                if time.time()-x>0.5:
                    write(700,350,tim,3)
                    if pygame.key.get_pressed()[pygame.K_SPACE] == 0:
                        print('start solve')
                        solve = 1
                        start_time = time.time()
                pygame.display.update()
                        
        else:
            if cube == 2:
                times[0].append(tim)
                fl = open('tw.txt','a')
                fl.write(tim+"\n")
                fl.close()
            elif cube == 3:
                times[1].append(tim)
                fl = open('thre.txt','a')
                fl.write(tim+"\n")
                fl.close()
            elif cube == 4:
                times[2].append(tim)
                fl = open('fou.txt','a')
                fl.write(tim+"\n")
                fl.close()
            elif cube == 5:
                times[3].append(tim)
                fl = open('fiv.txt','a')
                fl.write(tim+"\n")
                fl.close()
                
            solved = True
            pbs = pb_calc(times)
            print('end solve')
            solve = 0
        
    if solve>0:
        tim = (str(round((time.time()-start_time)*100)/100))
        write(700,350,tim,3)

    pygame.display.update()
    clock.tick(100)

        

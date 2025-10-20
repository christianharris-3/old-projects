import pygame, random, time, pickle

pygame.init()
screen = pygame.display.set_mode((1000, 700))
clock = pygame.time.Clock()
done = False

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
    for a in range(6):
        ti.append(float(tims[len(tims)-a-1]))
    ti.sort()
    del ti[4]
    del ti[0]
    return str(round((ti[0]+ti[1]+ti[2])/3*100)/100)

def calc_ao12(tims):
    ti = []
    for a in range(13):
        ti.append(float(tims[len(tims)-a-1]))
    ti.sort()
    del ti[11]
    del ti[0]
    return str(round((ti[0]+ti[1]+ti[2]+ti[3]+ti[4]+ti[5]+ti[6]+ti[7]+ti[8]+ti[9])/10*100)/100)

def calc_aotot(tims):
    for a in range(len(tims)-1):
        ti+=tims(a)
    return ti/len(tims)

def three():
    moves = ['U',"U'",'U2','R',"R'",'R2','L',"L'",'L2','F',"F'",'F2','D',"D'",'D2','B',"B'",'B2']
    scr = ''
    s = moves[random.randint(0,len(moves)-1)]
    for i in range(10):
        if i == 9:
            moves = ['U',"U'",'U2','R',"R'",'R2','L',"L'",'L2']
        s1 = moves[random.randint(0,len(moves)-1)]
        while s1[0] == s[0]:
            s1 = moves[random.randint(0,len(moves)-1)]
        s = s1
        scr = (scr+s1+' ')
    scr2 = ''
    moves = ['F',"F'",'F2','D',"D'",'D2','B',"B'",'B2']
    s = moves[random.randint(0,len(moves)-1)]
    for i in range(10):
        if i == 1:
            moves = ['U',"U'",'U2','R',"R'",'R2','L',"L'",'L2','F',"F'",'F2','D',"D'",'D2','B',"B'",'B2']
        s1 = moves[random.randint(0,len(moves)-1)]
        while s1[0] == s[0]:
            s1 = moves[random.randint(0,len(moves)-1)]
        s = s1
        scr2 = (scr2+s1+' ')  
    return scr, scr2

def two():
    moves = ['U',"U'",'U2','R',"R'",'R2','F',"F'",'F2']
    scr = ''
    s = moves[random.randint(0,8)]
    for i in range (10):
        s1 = moves[random.randint(0,8)]
        while s1[0] == s[0]:
            s1 = moves[random.randint(0,8)]
        s = s1
        scr = (scr+s1+' ')
    return scr   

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
    
       
times = [[],[],[]]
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

pb35 = 25
for z in range(len(times[1])-5):
    temp_times = []
    for i in range(5):
        temp_times.append(times[1][z+i])
    if float(pb35)>float(calc_ao5(temp_times)):
        pb35 = calc_ao5(temp_times)

pb312 = 25
for z in range(len(times[1])-12):
    temp_times = []
    for i in range(12):
        temp_times.append(times[1][z+i])
    if float(pb312)>float(calc_ao12(temp_times)):
        pb312 = calc_ao12(temp_times)

pb25 = 25
for z in range(len(times[0])-5):
    temp_times = []
    for i in range(5):
        temp_times.append(times[ 0][z+i])
    if float(pb25)>float(calc_ao5(temp_times)):
        pb25 = calc_ao5(temp_times)

pb212 = 25
for z in range(len(times[0])-12):
    temp_times = []
    for i in range(12):
        temp_times.append(times[0][z+i])
    if float(pb212)>float(calc_ao12(temp_times)):
        pb212 = calc_ao12(temp_times)

pb45 = 25
for z in range(len(times[2])-5):
    temp_times = []
    for i in range(5):
        temp_times.append(times[2][z+i])
    if float(pb45)>float(calc_ao5(temp_times)):
        pb45 = calc_ao5(temp_times)

pb412 = 25
for z in range(len(times[2])-12):
    temp_times = []
    for i in range(12):
        temp_times.append(times[2][z+i])
    if float(pb412)>float(calc_ao12(temp_times)):
        pb412 = calc_ao12(temp_times)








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
                    scramble,scramble2 = three()
                else:
                    scramble2 = ''
                    scramble = '1'
                solved = False
            if len(scramble) > 3: 
                write(700,120,(scramble),2)
            if scramble2 != 1:
                write(700,155,(scramble2),2)
        if cube == 2:
            pygame.draw.rect(screen, (250,250,250), pygame.Rect(0,60,140,740))
            pygame.draw.rect(screen, (80,80,80), pygame.Rect(3,63,134,734))
            pygame.draw.line(screen, (250,250,250),(0,100),(138,100),3)
            pygame.draw.line(screen, (250,250,250),(0,170),(138,170),3)
            write(70,82,'2X2',0)
            if len(times[0])>4:
                write(70,122,('ao5: '+calc_ao5(times[0])),0)
            else:
                write(70,122,('ao5: ---'),0)
                
            if len(times[0])>11:
                write(70,152,('ao12: '+calc_ao12(times[0])),0)
            else:
                write(70,152,('ao12: ---'),0)
            z = 0
            for y in range(len(times[0]),0,-1):
                write(70,((y*30)+170),(times[0][z]),2)
                write(25,((y*30)+170-scroll),(str(z+1)+'.'),1)
                z+=1
                
        elif cube == 3:
            pygame.draw.rect(screen, (250,250,250), pygame.Rect(0,60,140,740))
            pygame.draw.rect(screen, (80,80,80), pygame.Rect(3,63,134,734))
            pygame.draw.line(screen, (250,250,250),(0,100),(138,100),3)
            pygame.draw.line(screen, (250,250,250),(0,170),(138,170),3)
            write(70,82,'3X3',0)
            if len(times[1])>4:
                write(70,122,('ao5: '+calc_ao5(times[1])),0)
            else:
                write(70,122,('ao5: ---'),0)
            if len(times[1])>11:
                write(70,152,('ao12: '+calc_ao12(times[1])),0)
            else:
                write(70,152,('ao12: ---'),0)
            z = 0
            for y in range(len(times[1]),0,-1):
                if (y*30)-scroll>10:
                    write(85,((y*30)+170-scroll),(times[1][z]),2)
                    write(25,((y*30)+170-scroll),(str(z+1)+'.'),1)
                z+=1
                
        elif cube == 4:
            pygame.draw.rect(screen, (250,250,250), pygame.Rect(0,60,140,740))
            pygame.draw.rect(screen, (80,80,80), pygame.Rect(3,63,134,734))
            pygame.draw.line(screen, (250,250,250),(0,100),(138,100),3)
            pygame.draw.line(screen, (250,250,250),(0,170),(138,170),3)
            write(70,82,'4X4',0)
            if len(times[2])>4:
                write(70,122,('ao5: '+calc_ao5(times[2])),0)
            else:
                write(70,122,('ao5: ---'),0)
            if len(times[2])>11:
                write(70,152,('ao12: '+calc_ao12(times[2])),0)
            else:
                write(70,152,('ao12: ---'),0)
            z = 0
            for y in range(len(times[2]),0,-1):
                write(70,((y*30)+170+scroll),(times[2][z]),2)
                write(25,((y*30)+170-scroll),(str(z+1)+'.'),1)
                z+=1
                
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
                if time.time()-x>1:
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
            else:
                pass
            solved = True
            print('end solve')
            solve = 0
        
    if solve>0:
        tim = (str(round((time.time()-start_time)*100)/100))
        write(700,350,tim,3)

    pygame.display.update()
    clock.tick(100)

        

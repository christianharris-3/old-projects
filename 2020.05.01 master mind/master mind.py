import pygame,random,time
pygame.init()
clock = pygame.time.Clock()



def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def tringle(l,m,b):
    mx = pygame.mouse.get_pos()
    if mx[0]>l[0] and mx[0]<l[0]+100:
        if (mx[1]>m and mx[1]<l[1] and m<l[1]) or (mx[1]<m and mx[1]>l[1] and m>l[1]):
            pygame.draw.polygon(screen,(100,100,100),(l,(l[0]+50,m),(l[0]+100,l[1])))
            pre = pygame.mouse.get_pressed()
            if pre[0] and not b:
                return True,True
        else:
            pygame.draw.polygon(screen,(50,50,50),(l,(l[0]+50,m),(l[0]+100,l[1])))
    else:
        pygame.draw.polygon(screen,(50,50,50),(l,(l[0]+50,m),(l[0]+100,l[1])))
    return b,False

def display_prev(pr,oon,nums):
        if len(pr)<7:
            if not oon:
                for a in range(len(pr)):
                    for q in range(len(pr[a])):
                        pygame.draw.rect(screen,(150,150,150),pygame.Rect(50,(3-a)*100+250,len(pr[a])*150-50,75))
                        for e in range(len(pr[a])):
                            if pr[a][e][1] == 'n':
                                c = (100,0,0)
                            elif pr[a][e][1] == 'c':
                                c = (250,50,0)
                            else:
                                c = (0,150,0)
                            write(150*e+100,(3-a)*100+287,str(pr[a][e][0]),c,40)
                return False
            else:
                for a in range(len(pr)):
                    for q in range(len(pr[a])):
                        pygame.draw.rect(screen,(150,150,150),pygame.Rect(50,(3-a)*100+250,len(pr[a])*150-50,75))
                        for e in range(len(pr[a])):
                            if pr[a][e][1] == 'n':
                                c = (100,0,0)
                            elif pr[a][e][1] == 'c':
                                c = (250,50,0)
                            else:
                                c = (0,150,0)
                            write(150*e+100,(3-a)*100+287,str(pr[a][e][0]),(100,100,100),40)
                            pygame.draw.circle(screen,c,(20+len(pr[a])*150+e*20,(3-a)*100+287),10)
                return False
        else:
            u=0
            for b in pr[-1]:
                if b[1] != 'p':
                    u+=1
            if u>0:
                print('fail',nums)
                write(difficulty*75,500,'U LOSE',(255,255,255),200)
                pygame.display.update()
                time.sleep(1.5)
                return True
            else:
                return True
   
def go(b,d):
    mx = pygame.mouse.get_pos()
    if mx[0]>50+d*150 and mx[0]<150+d*150 and mx[1]>750 and mx[1]<850:
        pygame.draw.rect(screen,(100,100,100),pygame.Rect(50+d*150,750,100,100))
        write(100+d*150,800,'GO!',(150,150,150),50)
        pre = pygame.mouse.get_pressed()
        if pre[0] and not b:
            return True,True
    else:
        pygame.draw.rect(screen,(50,50,50),pygame.Rect(50+d*150,750,100,100))
        write(100+d*150,800,'GO!',(100,100,100),50)
    return b,False

def check(guesses,nums):
    out = []
    for a in range(len(guesses)):
        if nums[a] == guesses[a]:
            out.append([guesses[a],''])
        elif guesses[a] in nums:
            out.append([guesses[a],'c'])
        else:
            out.append([guesses[a],'n'])
    return out

def check2(guesses,nums):
    guess = guesses.copy()
    num = nums.copy()
    out = []
    if num[0] == guess[0]:
        out.append([''])
    elif guess[0] in num:
        out.append(['c'])
    else:
        out.append(['n'])
    del guess[0]
    del num[0]
    while guess!=[]:
        w = guess[0]
        if num[0] == w:
            out.insert(random.randint(0,len(out)),[''])
        elif guess[0] in num:
            out.insert(random.randint(0,len(out)),['c'])
        else:
            out.insert(random.randint(0,len(out)),['n'])
        del num[0]
        del guess[0]
    for i in range(len(guesses)):
        out[i].insert(0,guesses[i])
    return out

def gen(repeat,numnums):
    nums = []
    for a in range(difficulty):
        ran = random.randint(1,numnums)
        if not repeat:
            while ran in nums:
                ran = random.randint(1,numnums)
        nums.append(ran)
    return nums

def game(difficulty,repeat,oon,numnums):
    screen = pygame.display.set_mode((200+150*difficulty, 1000))
    button_pressed = False
    guesses = []
    prevg = []
    target = gen(repeat,numnums)
    done = False
    for w in range(difficulty):
        guesses.append(1)
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True                
        screen.fill((0, 0, 0))
        for a in range(difficulty):
            button_pressed,thing = tringle((50+a*150,700),650,button_pressed)
            if thing and guesses[a]<numnums: guesses[a]+=1
            button_pressed,thing = tringle((50+a*150,900),950,button_pressed)
            if thing and guesses[a]>1: guesses[a]-=1
            write(100+a*150,800,str(guesses[a]),(100,100,100),150)
            
        button_pressed,thing = go(button_pressed,difficulty)
        if thing:
            if oon:
                prevg.append(check2(guesses,target))
            else:
                prevg.append(check(guesses,target))
        done = display_prev(prevg,oon,target)
        if button_pressed:
            pre = pygame.mouse.get_pressed()
            if not pre[0]:
                button_pressed = False

        if prevg!=[]:
            u=0
            for b in prevg[-1]:
                if b[1] != '':
                    u+=1
            if u == 0:
                print('U WIN')
                print(6-len(prevg))
                write(300,500,'U WIN',(255,255,255),200)
                pygame.display.update()
                time.sleep(1.5)
                done = True
                   
        pygame.display.flip()
        clock.tick(60)
        
difficulty = 4
repeat = 0
oon = 0
numnums = 9
while 1:
    play = False
    moving = False
    movingg = False
    movinggg = False
    movingggg = False
    screen = pygame.display.set_mode((800, 1000))
    while not play:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        screen.fill((0,0,0))
        mx = pygame.mouse.get_pos()
        if mx[0]>100 and mx[0]<700 and mx[1]>300 and mx[1]<400:
            pygame.draw.rect(screen,(100,100,100),pygame.Rect(100,300,600,100))
            write(400,350,'BEGIN!',(150,150,150),50)
            pre = pygame.mouse.get_pressed()
            if pre[0] and not moving:
                play = True
        else:
            pygame.draw.rect(screen,(50,50,50),pygame.Rect(100,300,600,100))
            write(400,350,'BEGIN!',(100,100,100),50)
            
        pygame.draw.line(screen,(75,75,75),(200,500),(600,500),10)
        if not moving:
            pygame.draw.circle(screen,(100,100,100),(200+difficulty*20,500),20)
        else:
            pygame.draw.circle(screen,(150,150,150),(200+difficulty*20,500),20)
        if not pygame.mouse.get_pressed()[0]:
            moving = False
        if moving:
            mx = mx[0]
            if mx>220 and mx<600:
                difficulty = round((mx-200)/20)
        write(400,550,str(difficulty),(150,150,150),50)
        mx = pygame.mouse.get_pos()
        if mx[0]>180+difficulty*20 and mx[0]<220+difficulty*20 and mx[1]>480 and mx[1]<520:
            moving = True
        if difficulty>numnums:
            repeat=True

        pygame.draw.line(screen,(75,75,75),(310,600),(490,600),10)
        if not movingggg:
            pygame.draw.circle(screen,(100,100,100),(310+numnums*20,600),20)
        else:
            pygame.draw.circle(screen,(150,150,150),(310+numnums*20,600),20)
        if not pygame.mouse.get_pressed()[0]:
            movingggg = False
        if movingggg:
            mx = mx[0]
            if mx>330 and mx<490:
                numnums = round((mx-310)/20)
        write(400,650,str(numnums),(150,150,150),50)
        mx = pygame.mouse.get_pos()
        if mx[0]>290+numnums*20 and mx[0]<330+numnums*20 and mx[1]>580 and mx[1]<620:
            movingggg = True
            
        pygame.draw.line(screen,(75,75,75),(380,700),(420,700),10)
        if not movingg:
            pygame.draw.circle(screen,(100,100,100),(380+repeat*40,700),20)
        else:
            pygame.draw.circle(screen,(150,150,150),(380+repeat*40,700),20)
        if not pygame.mouse.get_pressed()[0]:
            movingg = False
        if movingg:
            mx = mx[0]
            if mx>380 and mx<420:
                repeat = round((mx-380)/40)
        if repeat:
            write(400,750,str(True),(150,150,150),50)
        else:
            write(400,750,str(False),(150,150,150),50)
        mx = pygame.mouse.get_pos()
        if mx[0]>360+movingg*40 and mx[0]<400+movingg*40 and mx[1]>680 and mx[1]<720:
            movingg = True

        pygame.draw.line(screen,(75,75,75),(380,800),(420,800),10)
        if not movinggg:
            pygame.draw.circle(screen,(100,100,100),(380+oon*40,800),20)
        else:
            pygame.draw.circle(screen,(150,150,150),(380+oon*40,800),20)
        if not pygame.mouse.get_pressed()[0]:
            movinggg = False
        if movinggg:
            mx = mx[0]
            if mx>380 and mx<420:
                oon = round((mx-380)/40)
        if oon:
            write(400,850,str(True),(150,150,150),50)
        else:
            write(400,850,str(False),(150,150,150),50)
        mx = pygame.mouse.get_pos()
        if mx[0]>360+movinggg*40 and mx[0]<400+movinggg*40 and mx[1]>780 and mx[1]<820:
            movinggg = True
            
        pygame.display.update()
    game(difficulty,repeat,oon,numnums)

import pygame,random,time
pygame.init()
screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()

class ollclass:
    def __init__(self,x,y,num,oll,alg,name,learned):
        self.x = x
        self.y = y
        self.num = num
        self.oll = oll
        self.alg = alg
        self.name = name
        self.learned = learned
    def draw(self,scroll,c,h):
        if self.oll != ['pass']:
            pygame.draw.rect(screen,(50,50,50),pygame.Rect(self.x+25+c,self.y+scroll+25,150,150))
            if self.oll[0]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+28,self.y+scroll+20),(self.x+c+72,self.y+scroll+20),3)
            if self.oll[1]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+78,self.y+scroll+20),(self.x+c+122,self.y+scroll+20),3)
            if self.oll[2]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+128,self.y+scroll+20),(self.x+c+172,self.y+scroll+20),3)
               
            if self.oll[3]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+20,self.y+scroll+28),(self.x+c+20,self.y+scroll+72),3)
            if self.oll[4]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+28,self.y+scroll+28,44,44))
            if self.oll[5]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+78,self.y+scroll+28,44,44))
            if self.oll[6]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+128,self.y+scroll+28,44,44))
            if self.oll[7]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+180,self.y+scroll+28),(self.x+c+180,self.y+scroll+72),3)

            if self.oll[8]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+20,self.y+scroll+78),(self.x+c+20,self.y+scroll+122),3)
            if self.oll[9]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+28,self.y+scroll+78,44,44))
            if self.oll[10]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+78,self.y+scroll+78,44,44))
            if self.oll[11]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+128,self.y+scroll+78,44,44))
            if self.oll[12]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+180,self.y+scroll+78),(self.x+c+180,self.y+scroll+122),3)

            if self.oll[13]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+20,self.y+scroll+128),(self.x+c+20,self.y+scroll+172),3)
            if self.oll[14]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+28,self.y+scroll+128,44,44))
            if self.oll[15]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+78,self.y+scroll+128,44,44))
            if self.oll[16]:
                pygame.draw.rect(screen,(100,255,0),pygame.Rect(self.x+c+128,self.y+scroll+128,44,44))
            if self.oll[17]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+180,self.y+scroll+128),(self.x+c+180,self.y+scroll+172),3)

            if self.oll[18]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+28,self.y+scroll+180),(self.x+c+72,self.y+scroll+180),3)
            if self.oll[19]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+78,self.y+scroll+180),(self.x+c+122,self.y+scroll+180),3)
            if self.oll[20]:
                pygame.draw.line(screen,(100,255,0),(self.x+c+128,self.y+scroll+180),(self.x+c+170,self.y+scroll+180),3)
            if h:
                pygame.draw.rect(screen,(0,100,0),pygame.Rect(self.x,self.y+scroll,200,200),5)


            if c == 0:
                if self.learned == True:
                    pygame.draw.line(screen,(0,150,0),(self.x+c+85,self.y+scroll+100),(self.x+c+95,self.y+scroll+120),10)
                    pygame.draw.line(screen,(0,150,0),(self.x+c+95,self.y+scroll+120),(self.x+c+115,self.y+scroll+85),10)
                else:
                    pygame.draw.line(screen,(255,0,0),(self.x+c+80,self.y+scroll+80),(self.x+c+120,self.y+scroll+120),10)
                    pygame.draw.line(screen,(255,0,0),(self.x+c+80,self.y+scroll+120),(self.x+c+120,self.y+scroll+80),10)
               
    def check_p(self,scroll,d,b):
        if self.oll != ['pass']:
            mx = pygame.mouse.get_pos()
            if not(mx[0]>320 and mx[0]<480 and mx[1]>720 and mx[1]<775):
                if mx[0]>self.x and mx[0]<self.x+200 and mx[1]>+self.y+scroll and mx[1]<self.y+scroll+200:
                    pre = pygame.mouse.get_pressed()
                    pygame.draw.rect(screen,(150,150,150),pygame.Rect(self.x+5,self.y+scroll+5,190,190),7)
                    if pre[0] and not b:
                        d = self.num
                        b = True
        return d,b
                   
def learnedalg(l,button_down,num):
    mx = pygame.mouse.get_pos()
    if mx[0]>600 and mx[0]<700 and mx[1]>100 and mx[1]<200:
        pygame.draw.rect(screen,(100,100,100),pygame.Rect(600,100,100,100))
        pre = pygame.mouse.get_pressed()
        if pre[0] and not button_down:
            button_down = True
            if l:
                fl = open('olls.txt','r')
                data = fl.readlines()
                fl.close()
                data[num] = '0\n'
                fl = open('olls.txt','w')
                fl.writelines(data)
                fl.close()
                return False,button_down
            else:
                fl = open('olls.txt','r')
                data = fl.readlines()
                fl.close()
                data[num] = '1\n'
                fl = open('olls.txt','w')
                fl.writelines(data)
                fl.close()
                return True,button_down
    else:
        pygame.draw.rect(screen,(120,120,120),pygame.Rect(600,100,100,100))
    if l:
        write(650,140,'Learned',255,1)
    else:
        write(650,140,'Unknown',255,1)
    write(650,160,'Case',255,1)
    pygame.draw.rect(screen,(70,70,70),pygame.Rect(600,100,100,100),5)
    return l,button_down
       
def text_objects(text, font, col, tog):
    if tog == 1:
        textSurface = font.render(text, True, (col,col,col))
    elif tog == 2:
        textSurface = font.render(text, True, (col,col,0))
    elif tog == 3:
        textSurface = font.render(text, True, (col,col,255))
    else:
        textSurface = font.render(text, True, (0,255,100))
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,tog):
    if tog == 2:
        largeText = pygame.font.Font('freesansbold.ttf',50)
    elif tog == 1:
        largeText = pygame.font.Font('freesansbold.ttf',18)
    elif tog == 3:
        largeText = pygame.font.Font('freesansbold.ttf',12)
    else:
        largeText = pygame.font.Font('freesansbold.ttf',80)
    TextSurf, TextRect = text_objects(text, largeText, col, tog)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

def learned_algs_calc(ollls):
    learned_algs = []
    for o in ollls:
        if o.learned:
            learned_algs.append(o)
    return learned_algs

def button(h,w,t,d,b):
    mx = pygame.mouse.get_pos()
    if mx[0]>270-w and mx[0]<530+w and mx[1]>220+h and mx[1]<275+h:
        pygame.draw.rect(screen,(70,70,70),pygame.Rect(270-w,220+h,260+w*2,55))
        pre = pygame.mouse.get_pressed()
        if pre[0] and not b:
            d = t
            b = True
    else:
        pygame.draw.rect(screen,(100,100,100),pygame.Rect(270-w,220+h,260+w*2,55))
    write(400,250+h,t,150,2)
    return d,b

def star_draw(stars,scroll):
    nstars = []
    for s in stars:
        pygame.draw.line(screen,(255,255,255),(s[0]-2,s[1]+scroll),(s[0]+2,s[1]+scroll),1)
        pygame.draw.line(screen,(255,255,255),(s[0],s[1]-2+scroll),(s[0],s[1]+2+scroll),1)
        if s[0]<800:
            nstars.append([s[0]+0.1,s[1]])
        else:
            nstars.append([s[0]-800,s[1]])
        if s[1]+scroll>800:
            nstars[len(nstars)-1][1]-=800
        elif s[1]+scroll<0:
            nstars[len(nstars)-1][1]+=800
    return nstars

def create_olls():
    olllls = [[[1,0,0,0,0,1,1,0,0,1,1,1,0,1,0,1,0,0,0,0,1],"R U R' U R U2 R'",'Sune'],
              [[0,0,1,0,1,1,0,0,0,1,1,1,0,0,0,1,0,1,1,0,0],"(R U2 R') U' R U' R'",'Anti Sune'],
              [[1,0,1,0,0,1,0,0,0,1,1,1,0,0,0,1,0,0,1,0,1],"(R U2 R')(U' R U R')(U' R U' R')",''],
              [[0,0,1,1,0,1,0,0,0,1,1,1,0,1,0,1,0,0,0,0,1],"R U2 R2 U' R2 U' R2 U2 R",''],
              [[0,0,0,0,1,1,1,0,0,1,1,1,0,0,0,1,0,0,1,0,1],"R2 D' R U2 R' D R U2 R",'Superman'],
              [[1,0,0,0,0,1,1,0,0,1,1,1,0,0,0,1,1,0,1,0,0],"r U R' U' r' F R F'",''],
              [[0,0,0,1,0,1,1,0,0,1,1,1,0,0,1,1,0,0,0,0,1],"F' r U R' U' r' F R",''],
              [['pass'],"",''],
              [[0,1,0,1,0,0,1,0,0,1,1,1,0,1,0,0,1,0,0,1,0],"F(R U R' U')F'",'T Shape'],
              [[1,1,0,0,0,0,1,0,0,1,1,1,0,0,0,0,1,0,1,1,0],"(R U R' U')(R' F R F')",'T Shape'],
              [[0,0,0,0,1,1,0,1,1,0,1,0,1,0,1,1,0,1,0,0,0],"R' U'(R' F R F')U R",'C Shape'],
              [[0,1,0,1,0,0,0,1,0,1,1,1,0,0,1,0,1,0,0,1,0],"R U R2 U' R' F R U R U' F'",'C Shape'],
              [[0,0,0,1,0,1,0,1,1,0,1,0,1,1,0,1,0,1,0,0,0],"R U2 R2 U' R U' R' U2 F R F'",'3 Lines'],
              [[1,0,0,0,0,1,0,1,1,0,1,0,1,0,0,1,0,1,1,0,0],"R U R' U R d' R U' R' F'",'line'],
              [[0,1,1,1,0,0,0,0,0,1,1,1,0,1,0,0,0,0,0,1,1],"f(R U R' U')(R U R' U')f'",'Line'],
              [[0,1,0,1,0,0,0,1,0,1,1,1,0,1,0,0,0,1,0,1,0],"(F R U R' U' R)F' r U R' U' r'",'Line'],
              [[1,1,0,0,0,0,0,1,0,1,1,1,0,0,1,0,0,0,0,1,1],"(r U' r' U')r U r'(F' U' F)",'Large L shape'],
              [[0,1,1,1,0,0,0,0,0,1,1,1,0,0,0,0,1,0,1,1,0],"(l U l' u)l u' l'(F U F')",'Large L shape'],
              [[0,1,0,1,0,0,1,0,0,1,1,1,0,0,0,0,0,1,1,1,0],"(r U r')(R U R' U')(r U' r')",'Large L shape'],
              [[0,1,0,0,1,0,0,1,0,1,1,1,0,1,0,0,0,0,0,1,1],"(l' U' l(L' U' L U)(l' U l)",'Large L shape'],
              [[0,1,1,0,1,0,0,0,0,1,1,1,0,1,0,0,1,0,0,1,0],"(R' F R U R' U' F')U R",'Big Lightning'],
              [[1,1,0,0,0,0,1,0,0,1,1,1,0,0,1,0,0,1,0,1,0],"(L F' L' U' L U F)U' L'",'Big Lightning'],
              [[0,1,0,0,1,0,1,0,0,1,1,1,0,0,1,0,1,0,0,1,0],"(R U R' U')M'(U R U' r')",'H Shape'],
              [['pass'],"",''],
              [[0,0,0,0,1,1,0,1,0,1,1,0,1,0,1,0,0,1,0,1,0],"F(U R U' R')F'",'P Shape'],
              [[0,0,0,1,0,1,1,0,1,0,1,1,0,1,0,0,1,0,0,1,0],"F'(L' U' L U)F",'P Shape'],
              [[0,1,0,1,0,0,0,1,0,1,1,0,1,0,1,1,1,0,0,0,0],"F U R U' F' U F R F'",'P Shape'],
              [[1,0,0,0,0,1,1,0,1,0,1,1,0,0,0,0,1,0,1,1,0],"R' U' F(U R U' R')F' R",'P Shape'],
              [[0,0,1,1,0,1,0,0,1,0,1,1,0,0,0,0,1,0,1,1,0],"R U2 R' U2 R' F R F'",'Small Lightning'],
              [[1,0,0,0,0,1,0,1,0,1,1,0,1,0,1,0,0,0,0,1,1],"(r U R' U)(R U2 r')",'Small Lightning'],
              [[0,1,1,1,0,0,0,0,0,1,1,0,1,0,0,1,1,0,1,0,0],"M U2(R' U' R U' R' U2 R)U M'",'Small Lightning'],
              [[1,1,0,0,0,0,0,1,1,0,1,1,0,0,1,1,0,0,0,0,1],"M U2(L U L' U L U2 L')U' M'",'Small Lightning'],
              [[0,0,0,0,1,1,0,1,0,1,1,0,1,0,0,0,1,0,1,1,0],"F R U' R' U' R U R' F'",'Fish Shape'],
              [[0,1,0,0,1,0,0,1,1,0,1,1,0,0,0,1,1,0,1,0,0],"R U2'(R2 F R F')(R U2 R')",'Fish Shape'],
              [[1,1,0,0,0,0,1,0,0,1,1,0,1,1,0,1,0,0,0,0,1],"(R U R' U)(R' F R F')(R U2 R')",'Fish Shape'],
              [[0,0,1,1,0,1,0,0,0,1,1,0,1,0,0,0,1,0,1,1,0],"(R U R' U' R' F)R2 U R' U' F'",'Fish Shape'],
              [[0,1,0,0,1,0,1,0,1,0,1,1,0,1,0,1,0,1,0,0,0],"R2 U R' B' R U' R2 U R B R'",'Awkward Shape'],
              [[0,1,0,0,1,0,1,0,0,1,1,0,1,1,0,1,0,1,0,0,0],"M U(R U R' U')(R' F R F')M'",'Awkward Shape'],
              [[0,1,0,0,1,0,1,0,1,0,1,1,0,0,0,1,0,0,1,0,1],"(R U' R' U2)R U y R U' R' U' F'",'Awkward Shape'],
              [[0,0,0,1,0,1,1,0,0,1,1,0,1,1,0,0,1,0,0,1,0],"R' U2(R U R' U)R y(F R U R' U' F')",'Awkward Shape'],
              [[0,0,1,1,0,1,0,0,0,1,1,0,1,1,0,0,0,0,0,1,1],"F(R U R' U')(R U R' U')F'",'Small L Shape'],
              [[1,0,0,0,0,1,0,1,1,0,1,1,0,0,0,0,0,1,1,1,0],"R' U'(R' F R F')(R' F R F')U R",'Small L Shape'],
              [[0,0,0,1,0,1,0,1,1,0,1,1,0,1,0,0,0,1,0,1,0],"(r U R' U)(R U' R' U)(R U2' r')",'Small L Shape'],
              [[0,0,0,1,0,1,0,1,0,1,1,0,1,1,0,0,0,1,0,1,0],"(l' U' L U')(L' U L U')(L' U2 l)",'Small L Shape'],
              [[0,0,1,1,0,1,0,0,1,0,1,1,0,1,0,0,0,0,0,1,1],"(R' F R' F')R2 U2' y(R' F R F')",'Small L Shape'],
              [[1,0,0,0,0,1,0,1,0,1,1,0,1,0,0,0,0,1,1,1,0],"R' F R2 B' R2' F' R2 B R'",'Small L Shape'],
              [[1,0,0,0,0,1,1,0,0,1,1,0,1,0,1,0,0,1,0,1,0],"(R U R' U)(R U' R' U')(R' F R F')",'W Shape'],
              [[0,0,1,0,1,1,0,0,1,0,1,1,0,1,0,0,1,0,0,1,0],"(L' U' L U')(L' U' L U')(L F' L' F)",'W Shape'],
              [[0,0,0,1,0,1,1,0,1,0,1,1,0,0,0,0,0,1,1,1,0],"l' U2 L U L' U l",'Square Shape'],
              [[0,0,0,0,1,1,0,1,0,1,1,0,1,1,0,0,0,0,0,1,1],"r U2' R' U' R U' r'",'Square Shape'],
              [[0,1,0,0,1,0,1,0,1,0,1,1,0,0,1,1,1,0,0,0,0],"M' U M U2 M' U M",'Arrow Shape'],
              [['pass'],"",''],
              [[0,1,0,1,0,0,0,1,1,0,1,0,1,1,0,0,0,1,0,1,0],"R U2(R2' F R F')U2'(R' F R F')",'Dot'],
              [[0,1,1,1,0,0,0,0,1,0,1,0,1,1,0,0,0,0,0,1,1],"(F R U R' U' F')(f R U R' U' f')",'Dot'],
              [[1,1,0,0,0,0,0,1,1,0,1,0,1,1,0,0,1,0,0,1,0],"(f R U R' U' f')U'(F R U R' U' F')",'Dot'],
              [[0,1,0,1,0,0,1,0,1,0,1,0,1,0,0,0,0,1,1,1,0],"(f R U R' U' f')U(F R U R' U' F')",'Dot'],
              [[0,1,1,0,1,0,0,0,1,0,1,0,1,1,0,0,1,0,0,1,0],"(R U R' U)(R' F R F')U2(R' F R F')",'Dot'],
              [[1,1,1,0,0,0,0,0,1,0,1,0,1,0,1,0,1,0,0,1,0],"(F R U R' U)y' R' U2(R' F R F')",'Dot'],
              [[0,1,0,0,1,0,1,0,1,0,1,0,1,1,0,0,0,1,0,1,0],"(M)U(R U R' U')M R'(F R F')",'Dot'],
              [[0,1,0,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,1,0],"M U R U R' U' M2(U R U' r')",'Dot']]
             
             
    ollls = []
    x=0
    y=0
    fl = open('olls.txt','r')
    lines = fl.read().splitlines()
    for o in range(len(olllls)):
        ollls.append(ollclass(x*200,y*200,o,olllls[o][0],olllls[o][1],olllls[o][2],int(lines[o])))
        x+=1
        if x==4:
            x=0
            y+=1
    fl.close()
    return ollls
           
stars = []
for s in range(100):
    star = [random.randint(0,800),random.randint(0,800)]
    stars.append(star)
   
done = False
display = 'main_screen'
ollls = create_olls()
button_down = False
scroll = 0
ran = random.randint(0,59)
learned_algs = learned_algs_calc(ollls)
ranr = random.randint(0,len(learned_algs)-1)
showing_alg = False
test_all = 0
testperc = []
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0, 0, 0))
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_DOWN]:
        if scroll>-2300:
            scroll-=10
    if pressed[pygame.K_UP]:
        if scroll<0:
            scroll+=10
    stars = star_draw(stars,scroll)
    if display == 'main_screen':
        write(400,150,'Full OLL Teacher',0,-1)
        display,button_down = button(0,0,'Reinforce',display,button_down)
        display,button_down = button(100,95,'Learn Chosen',display,button_down)
        display,button_down = button(200,-15,'Random',display,button_down)
        display,button_down = button(300,-15,'Choose',display,button_down)
        display,button_down = button(400,0,'Test All',display,button_down)
        if display == 'Learn Chosen':
            ranrc = []
            randl = 0
    elif display == 'Reinforce':
        learned_algs[ranr].draw(learned_algs[ranr].y*-1+200,learned_algs[ranr].x*-1+300,False)
        write(400,500,learned_algs[ranr].alg,100,2)
        write(400,600,learned_algs[ranr].name,100,2)
        if not showing_alg:
            show_alg,button_down = button(250,600,'Show Alg',display,button_down)
            if show_alg == 'Show Alg':
                showing_alg = True
        else:
            display,button_down = button(-100,-15,'New OLL',display,button_down)  
            if display == 'New OLL':
                display = 'Reinforce'
                showing_alg = False
                ranr = random.randint(0,len(learned_algs)-1)
    elif display == 'Learn Chosen':
        for o in ollls:
            if o.num in ranrc:
                o.draw(scroll,0,True)
            else:
                o.draw(scroll,0,False)
            tempran,button_down = o.check_p(scroll,display,button_down)
            if tempran != display:
                if tempran in ranrc:
                    ranrc.remove(tempran)
                else:
                    ranrc.append(tempran)
            if len(ranrc) != 0:
                pass
                display,button_down = button(-180,-15,'Learn',display,button_down)
    elif display == 'Learn':
        ollls[ranrc[randl]].draw(ollls[ranrc[randl]].y*-1+200,ollls[ranrc[randl]].x*-1+300,False)
        ollls[ranrc[randl]].learned,button_down = learnedalg(ollls[ranrc[randl]].learned,button_down,ollls[ranrc[randl]].num)
        write(400,500,ollls[ranrc[randl]].alg,100,2)
        write(400,600,ollls[ranrc[randl]].name,100,2)
        if not showing_alg:
            show_alg,button_down = button(250,600,'Show Alg',display,button_down)
            if show_alg == 'Show Alg':
                showing_alg = True
        else:
            display,button_down = button(-100,-15,'New OLL',display,button_down)  
            if display == 'New OLL':
                display = 'Learn'
                showing_alg = False
                randl = random.randint(0,len(ranrc)-1)
    elif display == 'Random':
        ollls[ran].draw(ollls[ran].y*-1+200,ollls[ran].x*-1+300,False)
        write(400,500,ollls[ran].alg,100,2)
        write(400,600,ollls[ran].name,100,2)
        if not showing_alg:
            show_alg,button_down = button(250,600,'Show Alg',display,button_down)
            if show_alg == 'Show Alg':
                showing_alg = True
        else:
            display,button_down = button(-100,-15,'New OLL',display,button_down)  
            if display == 'New OLL':
                display = 'Random'
                showing_alg = False
                ran = random.randint(0,59)
                while ran == 7 or ran == 23 or ran == 52:
                    ran = random.randint(0,59)
    elif display == 'Choose':
        for o in ollls:
            display,button_down = o.check_p(scroll,display,button_down)
            o.draw(scroll,0,False)
    elif display == 'Test All':
        ollls[test_all].draw(ollls[test_all].y*-1+200,ollls[test_all].x*-1+300,False)
        display,button_down = button(200,-10,'Success',display,button_down)
        display,button_down = button(300,-10,'Fail',display,button_down)
        if display == 'Success':
            testperc.append(1)
            if test_all == 6 or test_all == 22 or test_all == 50:
                test_all+=2
            else:
                test_all+=1
            if test_all == 60:
                display = 'Results'
        elif display == 'Fail':
            testperc.append(0)
            if test_all == 6 or test_all == 22 or test_all == 50:
                test_all+=2
            else:
                test_all+=1
            if test_all == 60:
                display = 'Results'
        if display != 'Results':
            display = 'Test All'
    elif display == 'Results':
        u = 0
        for i in testperc:
            u+=i
        write(400, 150, 'Results',100,2)
        write(400, 250, str(u)+'/57',100,2)
        write(400, 350, str(round(u/57*100))+'%',100,2)
    else:
        ollls[display].draw(ollls[display].y*-1+200,ollls[display].x*-1+300,False)
        write(400,500,ollls[display].alg,100,2)
        write(400,600,ollls[display].name,100,2)
        ollls[display].learned,button_down = learnedalg(ollls[display].learned,button_down,ollls[display].num)
        learned_algs = learned_algs_calc(ollls)
        if not showing_alg:
            show_alg,button_down = button(250,600,'Show Alg',display,button_down)
        if show_alg == 'Show Alg':
            showing_alg = True
    if display != 'main_screen':
        if type(display) == int:
            new_display = 'Choose'
        else:
            new_display = 'main_screen'
        display,button_down = button(500,-50,'Back',display,button_down)
        if display == 'Back':
            display = new_display
            showing_alg = False
            testperc = []
            test_all = 0
    if button_down:
        pre = pygame.mouse.get_pressed()
        if not pre[0]:
            button_down = False
    clock.tick(60)
    pygame.display.flip()
pygame.quit()

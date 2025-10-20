import pygame,math,random,time,copy
pygame.init()

class particle:
    def __init__(self,typ,cords):
        self.typ = typ
        self.cords = cords
        self.xc = random.randint(-5,5)
        self.yc = random.randint(-5,5)
    def moaw(self,screen):
        self.cords[0]+=round(self.xc)
        self.cords[1]+=round(self.yc)
        self.yc*=0.9
        self.xc*=0.9
        if self.typ == 'red':
            pygame.draw.rect(screen,(150,0,0),pygame.Rect(self.cords[0],self.cords[1],4,4))
        else:
            pygame.draw.rect(screen,(0,0,150),pygame.Rect(self.cords[0],self.cords[1],4,4))
                
class Main:
    def __init__(s):
        s.screen = pygame.display.set_mode((800, 1000),pygame.RESIZABLE)
        s.done = False
        #s.images = [pygame.image.load('hex.png').convert()]
        s.clock = pygame.time.Clock()
        size = random.randint(5,20)
        s.grid_width = 10
        s.grid_height = s.grid_width
        s.connect_num = 4
        s.ai_col = 'blue'
        s.bourd = [[0 for y in range(0,s.grid_width)] for x in range(0,s.grid_height)]
        s.dropping = False
        s.dropslide = 0
        s.dropslidevol = 0
        s.dropx = False
        s.dropy = False
        s.turn = 'red'
        s.winpos = []
        s.winner = []
        s.particles = []
        while not s.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    s.done = True
                elif event.type == pygame.VIDEORESIZE:
                    s.screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
            s.screen.fill((170,170,170))
            s.get_var()
            if s.winner == []:
                s.place()
            s.draw_bourd()
            for a in s.particles: a.moaw(s.screen)
            pygame.display.flip()
            s.clock.tick(60)
        pygame.quit()
    def place(s):
        if s.dropping == False:
            for a in range(s.grid_width):
                if pygame.Rect(a*(s.swm/s.grid_width)+s.swmi,s.shmi-(s.shm/s.grid_height),(s.swm/s.grid_width),(s.shm/s.grid_height)).collidepoint(s.mpos) and s.bourd[0][a] == 0:
                    if s.turn == 'red':
                        pygame.draw.rect(s.screen,(150,0,0),pygame.Rect(a*(s.swm/s.grid_width)+s.swmi,s.shmi-(s.shm/s.grid_height),(s.swm/s.grid_width),(s.shm/s.grid_height)))
                    else:
                        pygame.draw.rect(s.screen,(0,0,150),pygame.Rect(a*(s.swm/s.grid_width)+s.swmi,s.shmi-(s.shm/s.grid_height),(s.swm/s.grid_width),(s.shm/s.grid_height)))
                    if s.mprs[0]:
                        s.dropping = True
                        s.dropslide = 100
                        s.dropx = a
                        s.dropy = 0
            temp = -2
            if s.kprs[pygame.K_0]: temp = 0
            elif s.kprs[pygame.K_1]: temp = 1
            elif s.kprs[pygame.K_2]: temp = 2
            elif s.kprs[pygame.K_3]: temp = 3
            elif s.kprs[pygame.K_4]: temp = 4
            elif s.kprs[pygame.K_5]: temp = 5
            elif s.kprs[pygame.K_6]: temp = 6
            elif s.kprs[pygame.K_7]: temp = 7
            elif s.kprs[pygame.K_8]: temp = 8
            elif s.kprs[pygame.K_9]: temp = 9
            if temp != -2 or s.ai_col == s.turn:
                if s.ai_col == s.turn:
                    temp = s.ai_move()
                s.dropping = True
                s.dropslide = 100
                s.dropx = temp
                s.dropy = 0
            
    def drop(s):
        if s.dropping:
            if s.turn == 'red':
                pygame.draw.rect(s.screen,(150,0,0),pygame.Rect(s.swmi+s.dropx*round(s.swm/s.grid_width),s.shmi+s.dropy*round(s.shm/s.grid_height)-((s.dropslide/100)*(s.shm/s.grid_height)),round(s.swm/s.grid_width),round(s.shm/s.grid_height)))
            else:
                pygame.draw.rect(s.screen,(0,0,150),pygame.Rect(s.swmi+s.dropx*round(s.swm/s.grid_width),s.shmi+s.dropy*round(s.shm/s.grid_height)-((s.dropslide/100)*(s.shm/s.grid_height)),round(s.swm/s.grid_width),round(s.shm/s.grid_height)))
            s.dropslide-=s.dropslidevol
            s.dropslidevol+=2
            if s.dropslide <1:
                if s.dropy<s.grid_height-1 and s.bourd[s.dropy+1][s.dropx] == 0:
                    s.dropy+=1
                    s.dropslide = 100-s.dropslide
                else:
                    s.bourd[s.dropy][s.dropx] = s.turn
                    if s.turn == 'red':
                         s.turn = 'blue'
                    else:
                        s.turn = 'red'
                    s.dropslidevol = 0
                    s.dropx = False
                    s.dropy = False
                    s.dropping = False
                    s.winner,s.win_pos = s.win_detection(s.bourd)
                    if s.winner != []:
                        print(s.winpos)
                        for x in range(len(s.bourd)):
                             for y in  range(len(s.bourd[x])):
                                if not [x,y] in s.winpos and s.bourd[x][y] != 0:
                                    for a in range(50):
        
                                        s.particles.append(particle(s.bourd[x][y],[(y*round(s.shm/s.grid_height))+s.swmi+random.randint(0,round(s.shm/s.grid_height)),(x*round(s.swm/s.grid_width))+s.shmi+random.randint(0,round(s.swm/s.grid_width))]))
                                    s.bourd[x][y] = 0
                        for a in s.winpos:
                            s.bourd[a[0]][a[1]] = ('gold') 
    def win_detection(s,bourd):
        directions = [[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]]
        winpos = []
        for x in range(len(bourd)):
            for y in range(len(bourd[x])):
                for a in directions:
                    if s.bourd[x][y] != 0:
                        winpos.append([x,y])
                        for b in range(1,s.grid_width+s.grid_height):
                            if x+b*a[0]>-1 and x+b*a[0]<s.grid_width and y+b*a[1]>-1 and y+b*a[1]<s.grid_height:
                                if bourd[x+b*a[0]][y+b*a[1]] == 0:
                                    if b>s.connect_num-1:
                                        if s.bourd[x][y] == 'red':
                                            return 'red',winpos
                                        else:
                                            return 'blue',winpos
                                    else: winpos = []
                                    break
                                elif (bourd[x+b*a[0]][y+b*a[1]] == 'red' and bourd[x][y] == 'red') or (bourd[x+b*a[0]][y+b*a[1]]=='blue' and bourd[x][y] == 'blue'):
                                    winpos.append([x+b*a[0],y+b*a[1]])
                                else:
                                    if b>s.connect_num-1:
                                        if s.bourd[x][y] == 'red':
                                            return 'red',winpos
                                        else:
                                            return 'blue',winpos
                                    else:
                                        winpos = []
                                    break
                            else:
                                winpos = []
                                break
        return [],[]
    def get_var(s):
        s.sw = s.screen.get_width()
        s.sh = s.screen.get_height()
        s.swm = round(s.sw*0.9)
        s.shm = round(s.sh*0.7)
        s.swmi = round(s.sw*0.05)  
        s.shmi = round(s.sh*0.25)
        s.mpos = pygame.mouse.get_pos()
        s.mprs = pygame.mouse.get_pressed()
        s.kprs = pygame.key.get_pressed()
    def draw_bourd(s):
        for y in range(len(s.bourd)):
            for x in range(len(s.bourd[y])):
                if s.bourd[y][x] == 0:
                    pygame.draw.rect(s.screen,(255,255,255),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                elif s.bourd[y][x] == 'red':
                    pygame.draw.rect(s.screen,(150,0,0),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                elif s.bourd[y][x] == 'blue':
                    pygame.draw.rect(s.screen,(0,0,150),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                else:
                    if round(time.time())%2 == 0:
                        pygame.draw.rect(s.screen,(212,175,55),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                    else:
                        if s.winner[0] == 'red':
                            pygame.draw.rect(s.screen,(150,0,0),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                        else:
                            pygame.draw.rect(s.screen,(0,0,150),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)))
                            
        s.drop()
        for y in range(len(s.bourd)):
            for x in range(len(s.bourd[y])):
                pygame.draw.rect(s.screen,(100,100,100),pygame.Rect(x*(s.swm/s.grid_width)+s.swmi,y*(s.shm/s.grid_height)+s.shmi,(s.swm/s.grid_width),(s.shm/s.grid_height)),3)
    def ai_move(s):
        data = []
        for b in range(s.grid_width):
            item = s.ai_list_gen(copy.copy(s.bourd),0,b,'red')
            good = 0
            bad = 0
            for a in item:
                if a == 1: good+=1
                elif a == 2: bad+=1
            print(item,good,bad,b)
            data.append(good)
        indexx = 0
        maxx = data[0]
        print(data)
        for x in range(s.grid_width):
            if maxx>data[x]:
                maxx = data[x]
                indexx = x
        return indexx
    def ai_list_gen(s,brd,depth,x,col):
        nlist = []
        y = 0
        while y<s.grid_width-1 and brd[x][y+1]==0:
            y+=1
        ting = []
        for q in range(s.grid_width):
            ting.append([])
            for w in range(s.grid_width):
                if [q,w] != [x,y]:
                    ting[q].append(brd[q][w])
                else:
                    ting[q].append(col)
        brd = ting
        win,unimportant = s.win_detection(brd)
        if win == 'red':
            nlist.append(1)
            print(win)
        elif win == 'blue':
            nlist.append(2)
            print(win)
        elif depth<3:
            for a in range(s.grid_width):
                if col == 'red': lst = s.ai_list_gen(copy.copy(brd),depth+1,a,'blue')
                else: lst = s.ai_list_gen(copy.copy(brd),depth+1,a,'red')
                for b in lst:
                    nlist.append(b)
        #print(nlist)
        return nlist
            
        
            
        



Main()
        

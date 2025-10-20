import pygame
import time
from filehandling import *
import random
import copy
pygame.init()
screen=pygame.display.set_mode((600,600))
clock = pygame.time.Clock()
Scale = lambda original, new: new/original
BestScore = lambda x: x[1]

Black = (0,0,0)
Blue = (30, 22, 184)
White = (255,255,255)
Red = (255,0,0)
def text_object(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_object(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

class tblock:
    def __init__(self,bnum,game_seed,bourd,speed,bag):
        self.bnum = bnum
        self.speed = speed
        random.seed(game_seed)
        spawn = random.randint(0,len(bag)-1)
        self.type = bag[spawn]
        del bag[spawn]
        if self.type == 0: self.cords,self.col = [(0,0),(0,1),(1,0),(1,1)],(34,117,76)
        elif self.type == 1: self.cords,self.col = [(0,0),(0,1),(0,2),(0,-1)],(63,72,204)
        elif self.type == 2: self.cords,self.col = [(0,0),(0,-1),(1,0),(1,1)],(163,73,164)
        elif self.type == 3: self.cords,self.col = [(0,0),(0,-1),(-1,0),(-1,1)],(237,28,36)
        elif self.type == 4: self.cords,self.col = [(0,0),(0,1),(0,-1),(-1,1)],(255,242,0)
        elif self.type == 5: self.cords,self.col = [(0,0),(0,1),(0,-1),(1,1)],(185,122,87)
        elif self.type == 6: self.cords,self.col = [(0,0),(1,0),(0,1),(0,-1)],(180,180,180)
        self.y = 1
        self.x = 4
        self.r_press = False
        self.m_press = False
        self.f_press = False
        self.sliding = False
        self.rotation = 1
        self.movetick = self.speed #10 
        if self.collision_test(bourd):
            self.ded = True
        else:
            self.ded = False
    def move(self,bourd,kprs,ai,move_to):
        movements = []
        self.movetick-=1
        if self.movetick < 1:
            if self.sliding:
                self.movetick = 1
            else:
                self.movetick = self.speed
            movements.append('SLIDE')
        if not ai:
            if self.bnum == 1:
                if kprs[pygame.K_a]: movements.append('LEFT')
                if kprs[pygame.K_d]: movements.append('RIGHT')
                if kprs[pygame.K_s]: movements.append('F_SLIDE')
                if kprs[pygame.K_w]: movements.append('ROTATE')
                if self.m_press and not kprs[pygame.K_a] and not kprs[pygame.K_d]: self.m_press = False
                if self.r_press and not kprs[pygame.K_w]: self.r_press = False
                if self.f_press and not kprs[pygame.K_s]: self.f_press = False
            elif self.bnum == 2:
                if kprs[pygame.K_h]: movements.append('LEFT')
                if kprs[pygame.K_k]: movements.append('RIGHT')
                if kprs[pygame.K_j]: movements.append('F_SLIDE')
                if kprs[pygame.K_u]: movements.append('ROTATE')
                if self.m_press and not kprs[pygame.K_h] and not kprs[pygame.K_k]: self.m_press = False
                if self.r_press and not kprs[pygame.K_u]: self.r_press = False
                if self.f_press and not kprs[pygame.K_j]: self.f_press = False
            elif self.bnum == 3:
                if kprs[pygame.K_LEFT]: movements.append('LEFT')
                if kprs[pygame.K_RIGHT]: movements.append('RIGHT')
                if kprs[pygame.K_DOWN]: movements.append('F_SLIDE')
                if kprs[pygame.K_UP]: movements.append('ROTATE')
                if self.m_press and not kprs[pygame.K_LEFT] and not kprs[pygame.K_RIGHT]: self.m_press = False
                if self.r_press and not kprs[pygame.K_UP]: self.r_press = False
                if self.f_press and not kprs[pygame.K_DOWN]: self.f_press = False
        else:
            if self.rotation-1<move_to[0]:
                movements.append('ROTATE')
            elif self.x<move_to[1]:
                movements.append('RIGHT')
            elif self.x>move_to[1]:
                movements.append('LEFT')
            else:
                movements.append('F_SLIDE')
                

                
        if 'RIGHT' in movements and ((not self.m_press) or ai):
            self.m_press = True
            self.x+=1
            if self.collision_test(bourd): self.x-=1
        if 'LEFT' in movements and ((not self.m_press) or ai):
            self.m_press = True
            self.x-=1
            if self.collision_test(bourd): self.x+=1
        if 'ROTATE' in movements and ((not self.r_press) or ai):
            self.r_press = True
            temp_cords = self.cords.copy()
            self.rotate()
            if self.collision_test(bourd): self.cords = temp_cords
        if 'F_SLIDE' in movements and ((not self.f_press) or ai):
            self.f_press = True
            if self.sliding == True:
                self.sliding = False
            else:
                self.sliding = True
            self.movetick = 1
        if 'SLIDE' in movements:
            self.y+=1
            if self.collision_test(bourd):
                self.y-=1
                return True       
        return False
    def rotate(self):
        self.rotation+=1
        if self.type == 0:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(0,1),(1,0),(1,1)]
            elif self.rotation == 2: self.cords = [(0,0),(0,1),(1,0),(1,1)]
            elif self.rotation == 3: self.cords = [(0,0),(0,1),(1,0),(1,1)]
            elif self.rotation == 4: self.cords = [(0,0),(0,1),(1,0),(1,1)]
        elif self.type == 1:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(1,0),(2,0),(-1,0)]
            elif self.rotation == 2: self.cords = [(0,0),(0,1),(0,2),(0,-1)]
            elif self.rotation == 3: self.cords = [(0,0),(1,0),(2,0),(-1,0)]
            elif self.rotation == 4: self.cords = [(0,0),(0,1),(0,2),(0,-1)]
        elif self.type == 2:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(0,-1),(1,0),(1,1)]
            elif self.rotation == 2: self.cords = [(0,0),(1,0),(0,1),(-1,1)]
            elif self.rotation == 3: self.cords = [(0,0),(0,1),(-1,0),(-1,-1)]
            elif self.rotation == 4: self.cords = [(0,0),(-1,0),(0,-1),(1,-1)]
        elif self.type == 3:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(0,-1),(-1,0),(-1,1)]
            elif self.rotation == 2: self.cords = [(0,0),(1,0),(0,-1),(-1,-1)]
            elif self.rotation == 3: self.cords = [(0,0),(0,1),(1,0),(1,-1)]
            elif self.rotation == 4: self.cords = [(0,0),(-1,0),(0,1),(1,1)]
        elif self.type == 4:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(0,1),(0,-1),(-1,1)]
            elif self.rotation == 2: self.cords = [(0,0),(1,0),(-1,0),(-1,-1)]
            elif self.rotation == 3: self.cords = [(0,0),(0,-1),(0,1),(1,-1)]
            elif self.rotation == 4: self.cords = [(0,0),(-1,0),(1,0),(1,1)]
        elif self.type == 5:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(0,1),(0,-1),(1,1)]
            elif self.rotation == 2: self.cords = [(0,0),(1,0),(-1,0),(-1,1)]
            elif self.rotation == 3: self.cords = [(0,0),(0,-1),(0,1),(-1,-1)]
            elif self.rotation == 4: self.cords = [(0,0),(-1,0),(1,0),(1,-1)]
        elif self.type == 6:
            if self.rotation == 5: self.rotation = 1
            if self.rotation == 1: self.cords = [(0,0),(1,0),(0,1),(0,-1)]
            elif self.rotation == 2: self.cords = [(0,0),(0,-1),(1,0),(-1,0)]
            elif self.rotation == 3: self.cords = [(0,0),(-1,0),(0,-1),(0,1)]
            elif self.rotation == 4: self.cords = [(0,0),(0,1),(-1,0),(1,0)]
    def draw(self,wid,hei,x,screen,ax,ay):
        if ax == 69420:
            for a in self.cords: pygame.draw.rect(screen,self.col,pygame.Rect(((self.x+a[0])*wid)+x,((self.y+a[1])*hei)+44,wid,hei))
        else:
            for a in self.cords:
                pygame.draw.rect(screen,self.col,pygame.Rect(((ax+a[0])*wid)+x,((ay+a[1])*hei)+4,wid,hei))
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(((ax+a[0])*wid)+x,((ay+a[1])*hei)+4,wid,hei),3)
    def collision_test(self,bourd):
        collide = False
        for a in self.cords:
            if self.x+a[0]>9: collide = True
            elif self.x+a[0]<0: collide = True
            elif self.y+a[1]>19: collide = True
            elif bourd[self.y+a[1]][self.x+a[0]] != 0: collide = True
        return collide
        
class bourd_c:
    def __init__(s,x,w,game_seed,bnum,speed,ai,ai_info):
        s.bag = [x for x in range(0,7)]
        s.bnum = bnum
        s.speed = speed
        s.ai = ai
        s.ai_info = ai_info
        s.game_seed = game_seed
        s.bourd = [[0,0,0,0,0,0,0,0,0,0] for a in range(20)]
        s.set_size(x,w)
        s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag)
        s.in_hold_block = 0
        s.score = 0
        s.h_press = False
        s.ded = False
        s.tetris_timer = 0
        s.score_multiplier = 1
        s.streak = 0
        s.lines = 0
        s.move_to = [0,0]
        if ai: s.hold_swap()
        swap = False
        if ai: s.move_to,swap = s.find_movement()
        if swap: s.hold_swap()
    def set_size(s,x,w):
        s.x = x
        s.w = w
    def next_block_gen(s,height):
        s.next_blocks = []
        y_cord = 1.5
        old_bag = s.bag.copy()
        for a in range(4):
            temp_b = tblock(s.bnum,s.game_seed+a+1,s.bourd,s.speed,old_bag)
            if len(old_bag) == 0: old_bag = [x for x in range(0,7)]
            s.next_blocks.append([temp_b,y_cord])
            y_cord+=3.5
            if temp_b.type == 1: y_cord+=1
    def draw_bourd(s,screen,kprs,height,ai):
        if not s.ded:
            s.on_screen_block.draw(s.w/10,round((screen.get_height()-40)/20),s.x,screen,69420,69420)
            if s.on_screen_block.move(s.bourd,kprs,s.ai,s.move_to):
                newbourd = []
                for b in range(20):
                    newbourd.append([])
                    for c in range(10):
                        add = True
                        for a in s.on_screen_block.cords:
                            if c == a[0]+s.on_screen_block.x and b == a[1]+s.on_screen_block.y:
                                newbourd[b].append(s.on_screen_block.col)
                                add = False
                                break
                        if add:
                            newbourd[b].append(s.bourd[b][c])
                s.bourd = newbourd
                s.game_seed+=1
                s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag)
                if len(s.bag) == 0: s.bag = [x for x in range(0,7)]
                if s.on_screen_block.ded:
                    s.ded = True
                else:
                    s.score+=10
                if ai:
                    s.move_to,swap = s.find_movement()
                    if swap: s.hold_swap()

            new_line = True
            score_add = 0
            score_boost = -50
            while new_line:
                score_boost+=50
                new_line = False
                for a in range(len(s.bourd)):
                    line = True
                    for b in range(len(s.bourd[a])):
                        if s.bourd[a][b] == 0:
                            line = False
                    if line == True:
                        s.lines+=1
                        del s.bourd[a]
                        s.bourd.insert(0,[0,0,0,0,0,0,0,0,0,0])
                        new_line = True
                        score_add+=100+score_boost
                        break
                
            s.score+=score_add*s.score_multiplier
            if score_boost == 200:
                s.tetris_timer = time.time()
                s.score_multiplier=2
                s.streak+=1
            elif score_boost>0:
                s.score_multiplier = 1
                s.streak = 0

            if not s.ai:
                hold_swap = False
                if s.bnum == 1:
                    if kprs[pygame.K_q]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_q]: s.h_press = False
                elif s.bnum == 2:
                    if kprs[pygame.K_y]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_y]: s.h_press = False
                elif s.bnum == 3:
                    if kprs[pygame.K_RETURN]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_RETURN]: s.h_press = False
                if hold_swap and not s.h_press:
                    s.hold_swap()
            if s.ai and s.in_hold_block == 0:
                s.hold_swap()
                
            
            for y in range(len(s.bourd)):
                for x in range(len(s.bourd[y])):
                    if s.bourd[y][x] != 0:
                        pygame.draw.rect(screen,s.bourd[y][x],pygame.Rect(s.x+x*(s.w/10),43+y*((screen.get_height()-40)/20),(s.w/10),((screen.get_height()-40)/20)))
            pygame.draw.rect(screen,(150,0,0),pygame.Rect(s.x,43,round(s.w),screen.get_height()-47),8)
            for y in range(len(s.bourd)):
                for x in range(len(s.bourd[y])):
                    pygame.draw.rect(screen,(150,0,0),pygame.Rect(s.x+x*(s.w/10),43+y*((screen.get_height()-40)/20),(s.w/10),(screen.get_height())),2)
            write(s.x+round(s.w/2),20,str(s.score),(0,0,0),35,screen)
            write(s.x+round(s.w/8),20,'AI',(0,0,0),25,screen)

            if time.time()-s.tetris_timer <1.5:
                write(s.x+round(s.w/2),round(height/2)-50,'TETRIS!',(0,0,0),50,screen)
                write(s.x+round(s.w/2),round(height/2)+50,'Next Line: SCORE X '+str(s.score_multiplier),(0,0,0),22,screen)
    def hold_swap(s):
        temp_s = s.on_screen_block
        temp_h = s.in_hold_block
        s.h_press = True
        if s.in_hold_block == 0:
            s.game_seed+=1
            s.in_hold_block = s.on_screen_block
            s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag)
            if len(s.bag) == 0: s.bag = [x for x in range(0,7)]
            if s.on_screen_block.ded:
                s.ded = True
            else:
                s.score+=10
            s.on_screen_block.x = s.in_hold_block.x
            s.on_screen_block.y = s.in_hold_block.y
        else:
            s.in_hold_block.x = s.on_screen_block.x
            s.in_hold_block.y = s.on_screen_block.y
            temp = s.in_hold_block
            s.in_hold_block = s.on_screen_block
            s.on_screen_block = temp
        if s.on_screen_block.collision_test(s.bourd):
            s.on_screen_block = temp_s
            s.in_hold_block = temp_h
    def find_movement(s):
        calcs = [s.on_screen_block,s.in_hold_block]
        scores = [[],[]]
        maxx = [[],[]]
        indexx = [[],[]]
        other_values = [s.in_hold_block.type,s.on_screen_block.type]
        for j in range(2):
            for a in range (4):
                for b in range(10):
                    fake = copy.deepcopy(calcs[j])
                    fake.x = b
                    for y in range(a):
                        fake.rotate()
                    if not fake.collision_test(s.bourd):
                        while 1:
                            fake.y+=1
                            if fake.collision_test(s.bourd):
                                fake.y-=1
                                break
                        newbourd = []
                        for c in range(20):
                            newbourd.append([])
                            for d in range(10):
                                add = True
                                for e in fake.cords:
                                    if d == e[0]+fake.x and c == e[1]+fake.y:
                                        newbourd[c].append(2)
                                        add = False
                                        break
                                if add:
                                    if s.bourd[c][d] == 0:
                                        newbourd[c].append(0)
                                    else:
                                        newbourd[c].append(1)
                        values = [s.ai_info[15],s.ai_info[16],s.ai_info[17],s.ai_info[18],s.ai_info[19],s.ai_info[20],s.ai_info[21]]
                        scores[j].append([score_calculation(newbourd,s.ai_info)+(fake.y*s.ai_info[14])+values[other_values[j]],a,b])
            try:
                maxx[j] = scores[j][0][0]
            except:
                print(score,j)
            indexx[j] = 0
            for f in range(len(scores[j])):
                if scores[j][f][0]>maxx[j]:
                    maxx[j] = scores[j][f][0]
                    indexx[j] = f
        if maxx[1]>maxx[0] or False:
            return [scores[1][indexx[1]][1],scores[1][indexx[1]][2]],True
        else:
            return [scores[0][indexx[0]][1],scores[0][indexx[0]][2]],False

def score_calculation(bourd,ai_info):
    height = 20
    for a in range(len(bourd)):
        block = False
        for b in bourd[a]:
            if b!=0: block = True
        if not block: height-=1
        else: break
    height = 20-height

    holes_depth = 0
    for y in range(len(bourd)):
        for x in range(len(bourd[y])):
            if bourd[y][x] == 0:
                for z in range(y):
                    if bourd[y-z][x]!=0:
                        holes_depth+=1

    holes = 0
    for y in range(len(bourd)):
        for x in range(len(bourd[y])):
            if bourd[y][x] == 0:
                for z in range(y):
                    if bourd[y-z][x]!=0:
                        holes+=1
                        break

    lines = 0
    for y in range(len(bourd)):
        line = True
        for x in range(len(bourd[y])):
            if bourd[y][x]==0:
                line = False
        if line:
            lines+=1

    pits = 0
    heights = [0]
    for x in range(10):
        y = 0
        while y<20 and bourd[y][x] == 0:
            y+=1
        heights.append(y)
    heights.append(0)
    for a in range(1,11):
        if ((heights[a-1]-heights[a]>2) or (heights[a-1]-heights[a]<-2)) and ((heights[a]-heights[a+1]>2) or (heights[a]-heights[a+1]<-2)):
            pits+=1
    if pits!=0:
        pits-=1

    bump = 0
    for a in range(1,12):
        bump+=heights[a-1]-heights[a] 
    if lines!=4 and height>ai_info[7]:
        return (height*ai_info[1])-(holes_depth*ai_info[2])-((lines)*ai_info[3])-(holes*ai_info[4])-((pits-1)*ai_info[5])+(bump*ai_info[6])
    else:
        return (height*ai_info[8])-(holes_depth*ai_info[9])+(lines*ai_info[10])-(holes*ai_info[11])-((pits-1)*ai_info[12])+(bump*ai_info[13]) 

def message_display(text,XPos,YPos, col,Size):
	text_size = pygame.font.Font('freesansbold.ttf',Size)
	TextSurf, TextRect = text_objects(text, text_size, col)
	screen.blit(TextSurf, (int(XPos),int(YPos)))


def text_objects(text,font,col):
	textSurface = font.render(text, True, col)
	return textSurface, textSurface.get_rect()
    
def ReadScores():
    thing = get_data()
    Txt = [x.split(':') for x in thing]
    ReadTxt = [[(x[0].lower()).strip(),int(x[1])]for x in Txt] 
    return ReadTxt
##    try:
##        filename = 'scores.txt'
##        mode = 'r'
##        fh = open(filename,mode)
##        Txt = [x.split(':') for x in (fh.read().split('\n'))]
##        ReadTxt = [[(x[1].lower()).strip(),int(x[0])]for x in Txt]
##        fh.close()
##        return (ReadTxt)
##    except:
##        print('fail')
##    finally:
##        try:
##            fh.close()
##        except:
##            pass
##    return(False)

def ReadBoard():
        return([[0 for x in range(10)] for y in range(20)])

class PygameClass:
    def __init__(self, Scores, Board):
        self.Scores = Scores
        self.Sorted = sorted(self.Scores, key= BestScore, reverse=True)
        self.screen=pygame.display.set_mode((800,600),pygame.RESIZABLE)
        self.Board = Board
        self.bourd = (bourd_c(round((self.screen.get_width())*0.6),round((self.screen.get_width()/3)),random.randint(0,100000000),1,20,True,['Chris', #player
           1.5, #height
           0.5, #holedepth
           #line
           50,
           #holes
           200,
           #pits
           50,
           #bumps
           1,
           #surviveactive
           9,
           #survivalheight
           1,
           #survival hole depth
           0.5,
           #survival line
           30,
           #survival  holes
           100,
           #survival pits
           50,
           #survival bump
           1,
           #peace holy y
           3,
           #hold square
           0,
           #hold line
           30,
           #hold s
           5,
           #hold z
           5,
           #hold l
           3,
           #hold j
           3,
           #hold t
           15
           ]))
        self.draw()

    def drawScore(self):
        message_display("High Scores",10*self.WidthScale, 5*self.HeightScale, Red, int(70*(self.HeightScale)))
        
        pygame.draw.rect(self.screen,(Blue),pygame.Rect(10*self.WidthScale,75*self.HeightScale,400*self.WidthScale,515*self.HeightScale))

        self.bourd.draw_bourd(self.screen,pygame.key.get_pressed(),self.screen.get_height(),True)
        if self.bourd.ded:
                self.bourd = (bourd_c(round((self.screen.get_width())*0.6),round((self.screen.get_width()/3)),random.randint(0,100000000),1,20,True,['Chris', #player
           1.5, #height
           0.5, #holedepth
           #line
           50,
           #holes
           200,
           #pits
           50,
           #bumps
           1,
           #surviveactive
           9,
           #survivalheight
           1,
           #survival hole depth
           0.5,
           #survival line
           30,
           #survival  holes
           100,
           #survival pits
           50,
           #survival bump
           1,
           #peace holy y
           3,
           #hold square
           0,
           #hold line
           30,
           #hold s
           5,
           #hold z
           5,
           #hold l
           3,
           #hold j
           3,
           #hold t
           15
           ]))
        ting = []
        YCord =0
        for Person in (self.Sorted):
                if not Person[0] in ting:
                        if YCord >= 20:
                                break
                        message_display((str(YCord+1)+'. '+Person[0][:13]), 10*self.WidthScale, (YCord*25+80)*self.HeightScale, White, 30)
                        message_display(str(Person[1]), 250*self.WidthScale, (YCord*25+80)*self.HeightScale, White, 30)
                        YCord+=1
                        ting.append(Person[0])
        

        
    def draw(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.VIDEORESIZE:
                screen=pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                self.bourd.set_size(round((event.w)*0.6),round((event.w/3)))
        self.screen.fill(White)

        self.WidthScale = Scale(800, self.screen.get_width())
        self.HeightScale = Scale(600, self.screen.get_height())

        self.drawScore()

             

        clock.tick(100)
        pygame.display.update()
	
    def updateScores(self,Scores):
        self.Scores = Scores
        self.Sorted = sorted(self.Scores, key= BestScore, reverse=True)

        
def main():
    ReadTxt = False
    while ReadTxt == False:
        ReadTxt = ReadScores()
        TimeSinceReadScores = time.time()
    Board = False
    while Board == False:
        Board = ReadBoard()
        TimeSinceReadBoard = time.time()
        
    PygameObj = PygameClass(ReadTxt, Board)

    while True:
        if time.time() - TimeSinceReadScores > 5:
            ReadTxt = ReadScores()
            if ReadTxt != False:
                PygameObj.updateScores(ReadTxt)
            TimeSinceReadScores = time.time()

        PygameObj.draw()
        
main()

        
        
    
    


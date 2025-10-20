import pygame,math,random,time,copy,time
pygame.init()
game_seed = random.randint(0,1000000000)
def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

class tblock:
    def __init__(self,bnum,game_seed,bourd,speed,bag,controls):
        self.bnum = bnum
        self.speed = speed
        self.controls = controls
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
        elif self.type == 6: self.cords,self.col = [(0,0),(1,0),(0,1),(0,-1)],(195,195,195)
        self.y = 1
        self.x = 4
        self.move_hold = 10
        self.r_press = False
        self.m_press = False
        self.f_press = False
        self.sliding = False
        self.rotation = 1
        self.movetick = self.speed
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
            if self.m_press:
                if self.controls[1]:
                    self.move_hold-=1
            else:
                self.move_hold = 10
            buttons = [[pygame.K_a,pygame.K_d,pygame.K_s,pygame.K_w],[pygame.K_f,pygame.K_h,pygame.K_g,pygame.K_t],[pygame.K_j,pygame.K_l,pygame.K_k,pygame.K_i],[pygame.K_LEFT,pygame.K_RIGHT,pygame.K_DOWN,pygame.K_UP]]
            if kprs[buttons[self.bnum-1][0]]: movements.append('LEFT')
            if kprs[buttons[self.bnum-1][1]]: movements.append('RIGHT')
            if kprs[buttons[self.bnum-1][2]]: movements.append('F_SLIDE')
            if kprs[buttons[self.bnum-1][3]]: movements.append('ROTATE')
            if self.m_press and not kprs[buttons[self.bnum-1][0]] and not kprs[buttons[self.bnum-1][1]]: self.m_press = False
            if self.r_press and not kprs[buttons[self.bnum-1][3]]: self.r_press = False
            if self.f_press and not kprs[buttons[self.bnum-1][2]]: self.f_press = False

        else:
            if self.rotation-1<move_to[0]:
                movements.append('ROTATE')
            elif self.x<move_to[1]:
                movements.append('RIGHT')
            elif self.x>move_to[1]:
                movements.append('LEFT')
            else:
                movements.append('F_SLIDE')
                

                
        if 'RIGHT' in movements and (((not self.m_press) or ai) or self.move_hold<1):
            self.x+=1
            if not self.m_press:
                self.move_hold = 10
            self.m_press = True
            if self.collision_test(bourd): self.x-=1
        if 'LEFT' in movements and (((not self.m_press) or ai) or self.move_hold<1):
            self.x-=1
            if not self.m_press:
                self.move_hold = 10
            self.m_press = True
            if self.collision_test(bourd): self.x+=1
        if 'ROTATE' in movements and ((not self.r_press) or ai):
            self.r_press = True
            temp_cords = self.cords.copy()
            self.rotate()
            if self.collision_test(bourd): self.cords = temp_cords
        if 'F_SLIDE' in movements and ((not self.f_press) or ai):
            if not self.controls[2]:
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
    def __init__(s,x,w,game_seed,bnum,speed,ai,controls):
        s.bag = [x for x in range(0,7)]
        s.bnum = bnum
        s.controls = controls
        s.ai = ai
        s.game_seed = game_seed
        s.bourd = [[0,0,0,0,0,0,0,0,0,0] for a in range(20)]
        s.set_size(x,w)
        s.level = speed
        s.speed = 18-s.level
        s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag,controls)
        s.in_hold_block = 0
        s.score = 0
        s.h_press = False
        s.ded = False
        s.tetris_timer = 0
        s.score_multiplier = 1
        s.move_to = [0,0]
        s.lines = 0
        s.level_progress = 80
        s.tim = time.time()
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
            temp_b = tblock(s.bnum,s.game_seed+a+1,s.bourd,s.speed,old_bag,s.controls)
            if len(old_bag) == 0: old_bag = [x for x in range(0,7)]
            s.next_blocks.append([temp_b,y_cord])
            y_cord+=3.5
            if temp_b.type == 1: y_cord+=1
    def draw_bourd(s,screen,kprs,height,ai):
        if not s.ded:
            fake = copy.deepcopy(s.on_screen_block)
            fake.col = (100,100,100)
            while 1:
                fake.y+=1
                if fake.collision_test(s.bourd):
                    fake.y-=1
                    break
            fake.draw(s.w/10,round((screen.get_height()-40)/20),s.x,screen,69420,69420)
            s.next_block_gen(height)
            for a in range(len(s.next_blocks)):
                s.next_blocks[a][0].draw(s.w/10,round((screen.get_height()-40)/20),s.x,screen,12,s.next_blocks[a][1])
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
                s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag,s.controls)
                if len(s.bag) == 0: s.bag = [x for x in range(0,7)]
                if s.on_screen_block.ded:
                    s.ded = True
                    s.stop_time = time.time()
                    print(s.score/2,s.level*10**2,s.lines*50,s.stop_time-s.tim)
                    s.total_score = int((int(s.score/2)+(s.level*10**2)+s.lines*50)/int(s.stop_time-s.tim)*100)/100
                else:
                    s.score+=10
                if ai:
                    s.move_to,swap = s.find_movement()
                    if swap: s.hold_swap()

            new_line = True
            score_add = 0
            score_boost = -50
            nline = 0
            while new_line:
                score_boost+=50
                new_line = False
                for a in range(len(s.bourd)):
                    line = True
                    for b in range(len(s.bourd[a])):
                        if s.bourd[a][b] == 0:
                            line = False
                    if line == True:
                        del s.bourd[a]
                        s.bourd.insert(0,[0,0,0,0,0,0,0,0,0,0])
                        new_line = True
                        score_add+=100+score_boost
                        nline+=1
                        break
                
            if score_boost == 200:
                s.tetris_timer = time.time()
            s.score+=score_add
            s.level_progress-=score_add/10
            if s.level_progress<0 and s.speed>0:
                s.level_progress+=80
                s.level+=1
                s.speed-=1
            s.lines+=nline

            if not s.ai:
                hold_swap = False
                if s.bnum == 1:
                    if kprs[pygame.K_q]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_q]: s.h_press = False
                elif s.bnum == 2:
                    if kprs[pygame.K_y]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_r]: s.h_press = False
                elif s.bnum == 3:
                    if kprs[pygame.K_RETURN]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_u]: s.h_press = False
                elif s.bnum == 4:
                    if kprs[pygame.K_RETURN]: hold_swap = True
                    if s.h_press and not kprs[pygame.K_LSHIFT]: s.h_press = False
                if hold_swap and not s.h_press:
                    s.hold_swap()
            if s.ai and s.in_hold_block == 0:
                s.hold_swap()
                
            if time.time()-s.tetris_timer <1.5:
                write(s.x+round(s.w/2),round(height/2)-50,'TETRIS!',(0,0,0),100,screen)
            
            for y in range(len(s.bourd)):
                for x in range(len(s.bourd[y])):
                    if s.bourd[y][x] != 0:
                        pygame.draw.rect(screen,s.bourd[y][x],pygame.Rect(s.x+x*(s.w/10),43+y*((screen.get_height()-40)/20),(s.w/10),((screen.get_height()-40)/20)))
            pygame.draw.rect(screen,(150,0,0),pygame.Rect(s.x,43,round(s.w),screen.get_height()-47),8)
            for y in range(len(s.bourd)):
                for x in range(len(s.bourd[y])):
                    pygame.draw.rect(screen,(150,0,0),pygame.Rect(s.x+x*(s.w/10),43+y*((screen.get_height()-40)/20),(s.w/10),(screen.get_height())),2)
            write(s.x-round(s.w/4),int(screen.get_height()*0.5)-40,'lines: '+str(s.lines),(0,0,0),18,screen)
            write(s.x-round(s.w/4),int(screen.get_height()*0.5),'level: '+str(s.level),(0,0,0),18,screen)
            write(s.x-round(s.w/4),int(screen.get_height()*0.5)-80,'time: '+str(int(time.time()-s.tim)),(0,0,0),18,screen)
            pygame.draw.rect(screen,(0,0,0),pygame.Rect(s.x-round(s.w*0.4)-2,int(screen.get_height()*0.5)+40-2,s.w*0.3+4,304))
            pygame.draw.rect(screen,(50,50,50),pygame.Rect(s.x-round(s.w*0.4),int(screen.get_height()*0.5)+40,s.w*0.3,int(s.level_progress*3.75)))
            write(s.x+round(s.w/2),20,str(s.score),(0,0,0),35,screen)
            write(s.x-round(s.w/6),20,s.controls[0],(0,0,0),25,screen)
            if s.in_hold_block != 0: s.in_hold_block.draw(s.w/10,round(screen.get_height()/20),s.x,screen,-3,2.5)
            pygame.draw.rect(screen,(0,0,0),pygame.Rect(s.x-round(s.w*0.4375),round(height/16),round(s.w*0.375),round(height/4.4)),5)

        else:
            pygame.draw.rect(screen,(50,50,50),pygame.Rect(s.x-round(s.w/2),0,s.w*2,height))
            write(s.x+round(s.w/2),round(height/2)-300,str(s.controls[0]),(0,0,0),80,screen)
            write(s.x+round(s.w/2),round(height/2)-200,'time: '+str(int(s.stop_time-s.tim)),(0,0,0),40,screen)
            write(s.x+round(s.w/2),round(height/2)-100,'level: '+str(s.level),(0,0,0),40,screen)
            write(s.x+round(s.w/2),round(height/2),'score: '+str(s.score),(0,0,0),40,screen)
            write(s.x+round(s.w/2),round(height/2)+100,'lines: '+str(s.lines),(0,0,0),40,screen)
            write(s.x+round(s.w/2),round(height/2)+250,'Total: '+str(s.total_score),(0,0,0),80,screen)
    def hold_swap(s):
        temp_s = s.on_screen_block
        temp_h = s.in_hold_block
        s.h_press = True
        if s.in_hold_block == 0:
            s.game_seed+=1
            s.in_hold_block = s.on_screen_block
            s.on_screen_block = tblock(s.bnum,s.game_seed,s.bourd,s.speed,s.bag,s.controls)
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
                        values = [0,50,2,2,5,5,15]
                        scores[j].append([score_calculation(newbourd)+(fake.y*2)+values[other_values[j]],a,b])
            maxx[j] = scores[j][0][0]
            indexx[j] = 0
            for f in range(len(scores[j])):
                if scores[j][f][0]>maxx[j]:
                    maxx[j] = scores[j][f][0]
                    indexx[j] = f
        if maxx[1]>maxx[0]:
            return [scores[1][indexx[1]][1],scores[1][indexx[1]][2]],True
        else:
            return [scores[0][indexx[0]][1],scores[0][indexx[0]][2]],False
    
class Main:
    def __init__(s,game_seed,players,speed,scr,controls):
        s.done = False
        s.screen = scr
        s.players = players
        s.game_seed = game_seed
        s.clock = pygame.time.Clock()
        s.get_var()
        s.death_timer = 1000000000000000000000000000000000000
        mul = [1]
        for a in range(players):
            mul.append(mul[-1]+4)
        s.bourd = []
        for a in range(players):
            s.bourd.append(bourd_c(round((s.width/4)/players)*mul[a],round((s.width/4)/players)*2,game_seed,a+1,speed,False,controls[a]))
        while not s.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    s.done = True
                elif event.type == pygame.VIDEORESIZE:
                    s.screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                    s.get_var()
                    for a in range(players):
                        s.bourd[a].set_size(round((s.width/4)/players)*mul[a],round((s.width/4)/players)*2)
            s.screen.fill((255, 255, 255))
            s.run_functions()
            pygame.display.flip()
            s.clock.tick(20)
    def run_functions(s):
        s.get_var()
        death = True
        for a in s.bourd:
            if a.ai: a.draw_bourd(s.screen,s.kprs,s.height,True)
            else: a.draw_bourd(s.screen,s.kprs,s.height,False)
            if not a.ded: death = False
        if death and time.time()-s.death_timer<0:
            s.death_timer = time.time()
        pygame.draw.line(s.screen,(0,0,0),(0,0),(0,s.height),10)
        for a in range(s.players):
            pygame.draw.line(s.screen,(0,0,0),(round(s.width/s.players)*(a+1),0),(round(s.width/s.players)*(a+1),s.height),10)
    def get_var(s):
        s.width = s.screen.get_width()
        s.height = s.screen.get_height()
        s.mpos = pygame.mouse.get_pos()
        s.mprs = pygame.mouse.get_pressed()
        s.kprs = pygame.key.get_pressed()


def slider(h,m,num,minnum,maxnum,name,wid):
    mx = pygame.mouse.get_pos()
    if maxnum-minnum>300:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(minnum-30,h-30,maxnum+30-minnum+30,90))
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(minnum-30,h-30,maxnum+30-minnum+30,90),5)
    else:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(wid/2-150,h-30,300,90))
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(wid/2-150,h-30,300,90),5)
    pygame.draw.line(screen,(0,255,0),(minnum,h),(maxnum,h),10)
    if type(num) == int:
        tnum = num
    else:
        if num:
            tnum = 2
        else:
            tnum = 0
    if not m:
        pygame.draw.circle(screen,(0,150,0),(minnum+tnum*20,h),20)
    else:
        pygame.draw.circle(screen,(0,200,0),(minnum+tnum*20,h),20)
    if not pygame.mouse.get_pressed()[0]:
        m = False
    if m:
        if mx[0]>minnum and mx[0]<maxnum:
            if type(num)==int:
                num = round((mx[0]-minnum)/20)
            else:
                if mx[0]>400:
                    num = True
                else:
                    num = False
    write((maxnum+minnum)/2,h+35,(name+str(num)),(0,255,0),25,screen)
    if mx[0]>minnum-20+num*20 and mx[0]<minnum+20+num*20 and mx[1]>h-20 and mx[1]<h+20:
        m = True
    return m,num

def score_calculation(bourd):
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
        
    tetris_mode = True
    if tetris_mode:
        if lines!=4 and height>9:
            return height-(holes_depth/2)-((lines)*10)-(holes*200)-((pits-1)*50)+(bump/4)
        else:
            return height-(holes_depth/2)+(lines*30)-(holes*200)-((pits-1)*50)+(bump/4)
    return height-(holes_depth/2)+(lines*5)-(holes*20)-((pits-1)*50)+(bump/4)

players = 2
speed = 0
button_d = False
moving1 = False
moving2 = False
screen = pygame.display.set_mode((1000,1000),pygame.RESIZABLE)

#name, hold move, hold down
controls = [['Christian',False,False],
            ['Chris',True,True],
            ['Ryan',True,True],
            ['Dom',True,True]]
while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pass
    wid = screen.get_width()
    hei = screen.get_height()
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen,(255,0,0),pygame.Rect(wid/2-250,hei/6-60,500,120))
    pygame.draw.rect(screen,(0,0,255),pygame.Rect(wid/2-250,hei/6-60,500,120),5)
    write(wid/2,hei/6,'TETRIS',(0,255,0),100,screen)
    
    moving1,players = slider(hei/3,moving1,players,wid/2-40,wid/2+40,'Number Of Players: ',wid)
    moving2,speed = slider(hei/2.25,moving2,speed,wid/2-180,wid/2+180,'Starting Level: ',wid)
    
    mx = pygame.mouse.get_pos()
    if mx[0]>wid/2-100 and mx[0]<wid/2+100 and mx[1]>hei*0.8 and mx[1]<hei*0.8+100:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(wid/2-100,hei*0.8,200,100))
        pre = pygame.mouse.get_pressed()
        if pre[0] and not button_d:
            button_d = True
            score = Main(random.randint(0,10000),players,speed,screen,controls)
            button_d = False
    else:
        pygame.draw.rect(screen,(205,0,0),pygame.Rect(wid/2-100,hei*0.8,200,100))
    pygame.draw.rect(screen,(0,0,255),pygame.Rect(wid/2-100,hei*0.8,200,100),5)
    write(wid/2,hei*0.8+50,'GO',(0,255,0),100,screen)
    pygame.display.flip()
pygame.quit()

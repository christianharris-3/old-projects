import pygame,math,random,time
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()
walls_images = [pygame.image.load('wall_1.png').convert(),pygame.image.load('wall_2.png').convert(),pygame.image.load('wall_3.png').convert(),pygame.image.load('wall_4.png').convert()]
for x in range(len(walls_images)):
    walls_images[x].set_colorkey((255,255,255))
guns_images = pygame.image.load('weapons_images.png').convert()
guns_images.set_colorkey((255,255,255))
rounds = [pygame.image.load('ammo_sign.png').convert()]
for x in range(len(rounds)):
    rounds[x].set_colorkey((255,255,255))
back_ground_image = pygame.image.load('back ground image.png').convert()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("chiller", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class shot:
    def __init__(self,x,y,damage,aoe):
        self.x = x
        self.y = y
        self.aoe = aoe
        self.damage = damage
        s = 10
        self.die = 232
        self.landed = False
        self.lines = []
        for a in range(8):
            self.lines.append([[random.randint(self.x-10,self.x+10),random.randint(self.y-10,self.y+10)],[random.randint(self.x-10,self.x+10),random.randint(self.y-10,self.y+10)]])
    def draw(self):
        self.die-=1
        if self.die<50:
            if len(self.lines)>0:
                del self.lines[0]
                self.die = 100
            elif self.die<0:
                return True
        for a in self.lines: pygame.draw.line(screen,(100,100,100),a[0],a[1],2)
        pygame.draw.circle(screen,(150,100,20),(self.x,self.y),4)
        return False

class blood:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.xs = random.randint(-5,5)
        self.ys = random.randint(-3,12)
        self.max_height = random.randint(self.y-15,self.y+15)
        self.s = random.randint(1,3)
    def moaw(self):
        pygame.draw.circle(screen,(200,0,0),(self.x,self.y),self.s)
        if self.y>self.max_height and self.ys<0:
            if random.randint(0,100) == 69:
                return True
        else:
            self.x-=self.xs
            self.y-=self.ys
            self.xs*=0.8
            self.ys-=1
        return False
        
class enemy:
    def __init__(self,typ,speed,health,distance):
        self.typ = typ
        self.health = health
        self.distance = distance
        self.speed = speed
        self.max_health = health
        self.animation = 0
        self.animation_timer = 0
        self.y = random.randint(320,700)
        self.x = 800
        self.hit = False
        self.wall = False
        self.damage = 0
        if self.typ == 'swords_man': self.images = [pygame.image.load('swords_man_walking_1.png').convert(),pygame.image.load('swords_man_walking_2.png').convert(),pygame.image.load('swords_man_walking_3.png').convert(),pygame.image.load('swords_man_walking_4.png').convert(),pygame.image.load('swords_man_attacking_1.png').convert(),pygame.image.load('swords_man_attacking_2.png').convert(),pygame.image.load('swords_man_attacking_3.png').convert(),pygame.image.load('swords_man_attacking_4.png').convert(),pygame.image.load('swords_man_damage.png').convert()]
        elif self.typ == 'swords_man_armour': self.images = [pygame.image.load('swords_man_armour_walking_1.png').convert(),pygame.image.load('swords_man_armour_walking_2.png').convert(),pygame.image.load('swords_man_armour_walking_3.png').convert(),pygame.image.load('swords_man_armour_walking_4.png').convert(),pygame.image.load('swords_man_armour_attacking_1.png').convert(),pygame.image.load('swords_man_armour_attacking_2.png').convert(),pygame.image.load('swords_man_armour_attacking_3.png').convert(),pygame.image.load('swords_man_armour_attacking_4.png').convert(),pygame.image.load('swords_man_armour_damage.png').convert()]
        elif self.typ == 'pistol_man': self.images = [pygame.image.load('pistol_man_walking_1.png').convert(),pygame.image.load('pistol_man_walking_2.png').convert(),pygame.image.load('pistol_man_walking_3.png').convert(),pygame.image.load('pistol_man_walking_4.png').convert(),pygame.image.load('pistol_man_attacking_1.png').convert(),pygame.image.load('pistol_man_attacking_2.png').convert(),pygame.image.load('pistol_man_attacking_3.png').convert(),pygame.image.load('pistol_man_attacking_4.png').convert(),pygame.image.load('pistol_man_damage.png').convert()]
        for a in self.images:
            a.set_colorkey((255,255,255))
    def move(self,wall):
        if self.damage<1:
            if not self.wall:
                self.animation_timer += 1
                if self.animation_timer > self.speed:
                    self.animation+=1
                    self.animation_timer = 0
                    if self.animation > 3:
                        self.animation = 0
                        self.x-=12
                    if self.x-self.animation*3+round(self.animation_timer/self.speed*3)<self.distance and wall != 0:
                        self.x = self.distance
                        self.wall = True
                        self.animation = 4
                    if self.x<-50:
                        return True
            else:
                self.animation_timer += 1
                if self.animation_timer > 10:
                    self.animation+=1
                    self.animation_timer = 0
                    if self.animation > 6:
                        self.animation = 4
                        self.animation_timer = -10
                        self.hit = True
                if wall == 0:
                    self.wall = False
        else:
            self.animation = 3
        return False
    def draw(self):
        if self.damage>0:
            screen.blit(self.images[8],(self.x,self.y))
            self.damage-=1
        else:
            if not self.wall:
                screen.blit(self.images[self.animation],(self.x,self.y))
            else:
                screen.blit(self.images[self.animation],(self.x,self.y))
        if self.health != self.max_health:
            health_bar_move = self.animation*3+round(self.animation_timer/self.speed*3)
            pygame.draw.rect(screen,(0,0,0),pygame.Rect(self.x-health_bar_move+10,self.y-15,25,10))
            pygame.draw.rect(screen,(0,150,0),pygame.Rect(self.x+1-health_bar_move+10,self.y-14,self.health/self.max_health*23,8))
    def shot(self,bullets):
        for a in bullets:
            if a.die>230:
                if pygame.Rect(self.x-a.aoe,self.y-a.aoe,25+a.aoe*2,33+a.aoe*2).collidepoint((a.x,a.y)):
                    self.damage = 10
                    beg_h = self.health
                    self.health-=a.damage
                    end_h = self.health
                    if self.health<1:
                        self.health = 0
                        end_h = self.health
                        return True,beg_h-end_h,bullets.index(a)
                    return False,beg_h-end_h,bullets.index(a)
        return False,0,0
                
class Gun:
    def __init__(self,gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,round_price,bullets,num,gun_info):
        self.gun_info = gun_info
        self.mag = mag_size
        self.num = num
        self.rel_sped = rel_sped
        self.rel_timer = -10
        self.set_gun(gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,round_price,bullets,num)
        self.rel_timer = -10
        self.automatic_delay = 5
        self.curser_pos = [400,400]
        self.curser_slide = [0,0]
        self.curser_kickback_slide = [0,0]
        self.shoot_press = False
    def set_gun(self,gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,round_price,bullets,num):
        temp_rel = self.rel_timer*1.2
        if temp_rel>self.rel_sped: temp_rel = self.rel_sped
        self.gun_typ = gun_typ
        self.round_price = round_price
        self.mag_size = mag_size
        self.bullets = bullets
        self.rel_sped = rel_sped
        self.aim_zoom = aim_zoom
        self.aim_normal = aim_normal
        self.aim_back = aim_back
        self.sites_size = sites_size
        self.damage = damage
        self.aoe = aoe
        self.automatic = automatic
        self.kick_back = kick_back
        self.gun_info[self.num][0] = self.mag
        self.gun_info[self.num][1] = temp_rel
        if self.gun_info[num][0]>0:
            self.rel_timer = -10
        else:
            self.rel_timer = self.gun_info[num][1]
        self.num = num
        self.mag = self.gun_info[self.num][0]
        self.zoom = False
        self.shoot_zone = 100
        self.cs = 1200
        
        
    def curser_move(self):
        if pygame.mouse.get_pressed()[2]:
            self.zoom = True
            if self.cs>self.sites_size:
                self.cs*=0.8
                if self.cs<self.sites_size:
                    self.cs = self.sites_size
        else:
            self.zoom = False
            if self.cs<1200:
                self.cs*=1.2
                if self.cs>1200:
                    self.cs = 1200
    def curser_draw(self):
        pygame.mouse.set_visible(False)
        backing = (20,20,20)
        self.curser_move()
        if self.cs<1000:
            detail = 100
            dots = [[-10,-10],[-10,810],[810,810],[810,-10],[-10,-10]]
            for a in range(detail+1):
                dots.append([self.curser_pos[0]-round(math.sin((360/detail*a*math.pi)/180)*self.cs),self.curser_pos[1]-round(math.cos((360/detail*a*math.pi)/180)*self.cs)])
            pygame.draw.polygon(screen,backing,dots)
            pygame.draw.line(screen,backing,(self.curser_pos[0]-self.cs,self.curser_pos[1]),(self.curser_pos[0]-self.cs*0.8,self.curser_pos[1]),5)
            pygame.draw.line(screen,backing,(self.curser_pos[0],self.curser_pos[1]-self.cs),(self.curser_pos[0],self.curser_pos[1]-self.cs*0.8),5)
            pygame.draw.line(screen,backing,(self.curser_pos[0]+self.cs,self.curser_pos[1]),(self.curser_pos[0]+self.cs*0.8,self.curser_pos[1]),5)
            pygame.draw.line(screen,backing,(self.curser_pos[0],self.curser_pos[1]+self.cs),(self.curser_pos[0],self.curser_pos[1]+self.cs*0.8),5)
        pygame.draw.line(screen,backing,(self.curser_pos[0],self.curser_pos[1]-10),(self.curser_pos[0],self.curser_pos[1]+10),3)
        pygame.draw.line(screen,backing,(self.curser_pos[0]-10,self.curser_pos[1]),(self.curser_pos[0]+10,self.curser_pos[1]),3)
        dots = []
        if self.rel_timer>0:
            semi_circle = 100-int(self.rel_timer/self.rel_sped*100)
        else:
            semi_circle = 101
        circle_width = 3
        for a in range(semi_circle):
            dots.append([self.curser_pos[0]-round(math.sin((360/100*a*math.pi)/180)*self.shoot_zone),self.curser_pos[1]-round(math.cos((360/100*a*math.pi)/180)*self.shoot_zone)])
        for b in range(semi_circle,0,-1):
            dots.append([self.curser_pos[0]-round(math.sin((360/100*(b)*math.pi)/180)*(self.shoot_zone+circle_width)),self.curser_pos[1]-round(math.cos((360/100*(b)*math.pi)/180)*(self.shoot_zone+circle_width))])
        if len(dots)>2:
            pygame.draw.polygon(screen,backing,dots)
        distance = int(300/self.mag_size)
        if distance>25: distance = 25
        for a in range(self.mag_size):
            if a<self.mag:
                screen.blit(rounds[0],((a*distance)+5,5))
        screen.blit(guns_images,(350,5),(0,self.num*60,204,60))

    def curser_stuf(self,shoot_holes,game_info):
        if self.automatic:
            self.automatic_delay -=1
            if self.automatic_delay < 1:
                self.shoot_press = False
        self.rel_timer-=1
        if self.rel_timer == 0:
            self.mag = self.mag_size
        if pygame.mouse.get_pressed()[0] and not self.shoot_press and self.rel_timer<0:
            shoot_holes,game_info = self.shoot(shoot_holes,game_info)
            self.shoot_press = True
            self.automatic_delay = 5
            game_info[1]+=self.bullets
        elif not pygame.mouse.get_pressed()[0] and not self.automatic:
            self.shoot_press = False
        if self.shoot_zone>self.aim_zoom and self.zoom:self.shoot_zone-=self.aim_back
        elif self.shoot_zone>self.aim_normal and not self.zoom:self.shoot_zone-=self.aim_back
        elif not self.zoom: self.shoot_zone = self.aim_normal
        old_pos = pygame.mouse.get_pos()
        pygame.mouse.set_pos(400,400)
        for a in range(2): self.curser_slide[a]*=0.8
        for a in range(2): self.curser_kickback_slide[a]*=0.8
        self.curser_slide[0]+=old_pos[0]-400+(random.randint(-10,10)/100)
        self.curser_slide[1]+=old_pos[1]-400+(random.randint(-10,10)/100)
        if self.zoom: sped = 4
        else: sped = 2
        self.curser_pos[0]+=self.curser_slide[0]/sped
        self.curser_pos[1]+=self.curser_slide[1]/sped
        self.curser_pos[0]+=self.curser_kickback_slide[0]
        self.curser_pos[1]+=self.curser_kickback_slide[1]
        
        if self.curser_pos[0]>790: self.curser_pos[0] = 790
        elif self.curser_pos[0]<10: self.curser_pos[0] = 10
        if self.curser_pos[1]>700: self.curser_pos[1] = 700
        elif self.curser_pos[1]<300: self.curser_pos[1] = 300
        
        if self.curser_slide[0]<-10: self.curser_slide[0] = -10
        elif self.curser_slide[0]>10: self.curser_slide[0] = 10
        if self.curser_slide[1]<-10: self.curser_slide[1] = -10
        elif self.curser_slide[1]>10: self.curser_slide[1] = 10
        
        self.curser_draw()
        return shoot_holes,game_info

    def shoot(self,shoot_holes,game_info):
        for a in range(self.bullets):
            game_info[3]+=self.round_price
            shoot_holes.append(shot(round(self.curser_pos[0])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),round(self.curser_pos[1])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),self.damage,self.aoe))
        self.shoot_zone+=self.kick_back
        self.curser_kickback_slide[0]+=random.randint(int(-self.kick_back/10),int(self.kick_back/10))
        self.curser_kickback_slide[1]+=random.randint(-self.kick_back,int(-self.kick_back*0.7))
        self.mag-=1
        if self.mag<1:
            self.rel_timer = self.rel_sped
        return shoot_holes,game_info

def rock_gen(h,t):
    detail = 80
    blocks = [[810,h-t],[810,h],[-10,h],[-10,h-t]]
    for a in range(80):
        blocks.append([int(800/detail*a),random.randint(h-t,h-20)])
    return blocks

def main(gun,shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall,wall_health,level,game_info):
    win = False
    if random.randint(0,level[0]) == 0:
        create = False
        enemy_info = [['swords_man',random.randint(9,11),random.randint(17,20),32],['swords_man_armour',random.randint(12,15),random.randint(50,60),32],['pistol_man',random.randint(7,9),random.randint(25,35),random.randint(180,220)]]
        if level[4] == 0 and level[5] == 0 and level[6] == 0 and len(enemies) == 0:
            win = True
        else:
            while not create and not (level[4] == 0 and level[5] == 0 and level[6] == 0 and len(enemies)):
                weight = random.randint(0,100)
                for a in range(3):
                    if weight<level[a+1]:
                        if level[a+4]>0:
                            enemies.append(enemy(enemy_info[a][0],enemy_info[a][1],enemy_info[a][2],enemy_info[a][3]))
                            create = True
                            level[a+4]-=1
    pygame.draw.polygon(screen,(100,100,100),t_rock_map)
    pygame.draw.polygon(screen,(50,150,10),g_rock_map)
    pygame.draw.rect(screen,(50,150,10),pygame.Rect(0,300,800,500))
    bul_kill = []
    for a in shoot_holes:
        if a.draw():
            bul_kill.append(a)
    for a in bul_kill:
        shoot_holes.remove(a)
    kill = []
    for a in bloods:
        if a.moaw():
            kill.append(a)
    for a in kill:
        bloods.remove(a)
    kill = []
    done = False
    for a in enemies:
        if a.move(wall):
            done = True
        if a.hit:
            a.hit = False
            wall_health-=1
        a.draw()
        death,damage,hit_by = a.shot(shoot_holes)
        game_info[0]+=damage
        if damage>0 and not shoot_holes[hit_by].landed:
            game_info[2]+=1
            shoot_holes[hit_by].landed = True
        if death:
            for b in range(random.randint(8,20)):
                bloods.append(blood(a.x+5,a.y+10))
            kill.append(a)
    for a in kill:
        enemies.remove(a)
    if wall!=0:
        screen.blit(walls_images[wall],(5,275))
    pygame.draw.polygon(screen,(100,100,100),b_rock_map)
    shoot_holes,game_info = gun.curser_stuf(shoot_holes,game_info)
    pygame.draw.rect(screen,(0,0,0),pygame.Rect(10,50,304,34))
    if wall_health>0:
        pygame.draw.rect(screen,(0,150,0),pygame.Rect(12,52,wall_health/(wall*100)*300,30))
    return shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall_health,done,level,win,game_info

def button(rectt,txt,mpos,mprs):
    if rectt.collidepoint(mpos):
        pygame.draw.rect(screen,(50,50,50),rectt)
        if mprs[0]: return True
    else:
        pygame.draw.rect(screen,(30,30,30),rectt)
    write(rectt.centerx,rectt.centery,txt,(0,180,0),45)
    pygame.draw.rect(screen,(100,100,100),rectt,4)
    return False
    
def pause(mpos,mprs):
    pygame.mouse.set_visible(True)
    pygame.draw.rect(screen,(10,10,10),pygame.Rect(180,220,440,360))
    pygame.draw.rect(screen,(100,100,100),pygame.Rect(180,220,440,360),5)
    write(400,270,'Shooter',(255,255,255),80)
    if button(pygame.Rect(280,320,240,60),'Return To Game',mpos,mprs): return 0
    if button(pygame.Rect(280,400,240,60),'Exit Game',mpos,mprs): return -1
    if button(pygame.Rect(280,480,240,60),'Main Menu',mpos,mprs): return 2
    return False

def game(possible_gun,guns,level,wall):
    shoot_holes = []
    enemies = []
    bloods = []
    game = 0
    won = False
    main_menu_mode = 0
    main_menu_mode_prev = 0
    gun_num = 0
    wall_health = wall*100
    done = False
    esc_press = False
    timee = time.time()
    game_info = [0,0,0,0]
    gun_info = [[guns[a][1],guns[a][2]] for a in range(len(guns))]
    gun = Gun(guns[gun_num][0],guns[gun_num][1],guns[gun_num][2],guns[gun_num][3],guns[gun_num][4],guns[gun_num][5],guns[gun_num][6],guns[gun_num][7],guns[gun_num][8],guns[gun_num][9],guns[gun_num][10],guns[possible_gun[gun_num]][11],guns[possible_gun[gun_num]][12],gun_num,gun_info)
    t_rock_map = rock_gen(300,80)
    b_rock_map = rock_gen(800,80)
    g_rock_map = rock_gen(300,30)
    pygame.mouse.set_pos([400,400])
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if len(possible_gun)>1:
                    new = False
                    if event.button == 4:
                        gun_num-=1
                        if gun_num == -1: gun_num = len(possible_gun)-1
                        new = True
                    if event.button == 5:
                        gun_num+=1
                        if gun_num == len(possible_gun): gun_num = 0
                        new = True
                    if new: gun.set_gun(guns[possible_gun[gun_num]][0],guns[possible_gun[gun_num]][1],guns[possible_gun[gun_num]][2],guns[possible_gun[gun_num]][3],guns[possible_gun[gun_num]][4],guns[possible_gun[gun_num]][5],guns[possible_gun[gun_num]][6],guns[possible_gun[gun_num]][7],guns[possible_gun[gun_num]][8],guns[possible_gun[gun_num]][9],guns[possible_gun[gun_num]][10],guns[possible_gun[gun_num]][11],guns[possible_gun[gun_num]][12],possible_gun[gun_num])


        kprs = pygame.key.get_pressed()
        if kprs[pygame.K_ESCAPE] and not esc_press:
            if game == 0:
                game = 1
                esc_press = True
            elif game == 1:
                game = 0
                esc_press = True
        elif not kprs[pygame.K_ESCAPE]:
            esc_press = False
            
            
        mpos = pygame.mouse.get_pos()
        mprs = pygame.mouse.get_pressed()
        if wall_health<0:
            wall = 0
        if game == 0:
            screen.fill((0,0,255))
            shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall_health,don,level,win,game_info = main(gun,shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall,wall_health,level,game_info)
            if don:
                won = False
                game = 3
            elif win == True:
                won = True
                game = 3
        elif game == 1:
            gam = pause(mpos,mprs)
            if gam != False:
                game = gam
        elif game == 2:
            screen.blit(back_ground_image,(0,0))
            if main_menu_mode == 0:
                pygame.draw.polygon(screen,(10,10,10),[(300,180),(330,210),(470,210),(500,180),(470,150),(330,150)])
                pygame.draw.polygon(screen,(100,100,100),[(300,180),(330,210),(470,210),(500,180),(470,150),(330,150)],5)
                write(400,182,'SHOOTER',(255,255,255),50)
                if button(pygame.Rect(200,260,400,60),'Levels',mpos,mprs): main_menu_mode_prev,main_menu_mode = main_menu_mode,1
                if button(pygame.Rect(200,360,400,60),'Weapons',mpos,mprs): main_menu_mode_prev,main_menu_mode = main_menu_mode,2
        elif game == 3:
            pygame.mouse.set_visible(True)
            finished_timer = time.time()
            zoom_end_increase = 1
            game = 4
            game_info.append(wall*100-wall_health)
        elif game == 4:
            screen.blit(back_ground_image,(0,0))
            if won:
                write(400,80,'Level Complete!',(255,255,255),100)
                pygame.draw.rect(screen,(40,40,40),pygame.Rect(100,150,280,360))
                pygame.draw.rect(screen,(100,100,100),pygame.Rect(100,150,280,360),5)
                pygame.draw.rect(screen,(100,100,100),pygame.Rect(100,240,280,90),5)
                pygame.draw.line(screen,(100,100,100),(100,420),(380,420),5)
                pygame.draw.rect(screen,(40,40,40),pygame.Rect(100,560,280,90))
                pygame.draw.rect(screen,(100,100,100),pygame.Rect(100,560,280,90),5)
                write(240,195,'Damage',(255,255,255),60)
                write(240,285,'Accuracy',(255,255,255),60)
                write(240,375,'Ammo Costs',(255,255,255),60)
                write(240,465,'Wall Repair',(255,255,255),60)
                write(240,605,'Total',(255,255,255),60)
                if time.time()-finished_timer>1: write(540,195,str(game_info[0]),(255,255,255),60)
                if time.time()-finished_timer>2: write(540,285,str(int(game_info[2]/game_info[1]*100))+'%',(255,255,255),60)
                if time.time()-finished_timer>3: write(540,375,str(game_info[3]),(255,255,255),60)
                if time.time()-finished_timer>4: write(540,465,str(game_info[4]),(255,255,255),60)
                total = int(game_info[0]*((int(game_info[2]/game_info[1])*100)/10)-game_info[3]-game_info[4])
                if total<0: total = 0
                if time.time()-finished_timer>5: write(540,605,str(total),(255,255,255),60)
                if time.time()-finished_timer>6:
                    if button(pygame.Rect(300,700,200,80),'Continue',mpos,mprs): game = 2
            else:
                write(400,350,'Level Failed!',(250,0,0),200)
                if time.time()-finished_timer>2:
                    if button(pygame.Rect(300,500,200,80),'Continue',mpos,mprs): game = 2
        elif game == -1:
            done = True
        if game>1:
            if button(pygame.Rect(660,720,100,60),'QUIT',mpos,mprs):
                done = True
                won = False
        pygame.display.flip()
        clock.tick(60)
    timee = round(time.time()-timee)
#gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,round_price,bullets
guns = [['Pistol',12,200,8,20,1.4,100,10,1,False,20,3,1],
        ['SMG',30,300,14,25,1,150,8,1,True,8,1,1],
        ['Shot Gun',8,600,25,50,2,180,50,1,False,40,10,5],
        ['LMG',50,400,8,20,1.2,130,10,1,True,9,2,1],
        ['Sniper',4,400,3,12,0.6,80,200,1,False,60,20,1],
        ['RPG',2,500,15,40,0.8,120,800,80,False,80,100,1],
        ['NUKE',1,2000,30,60,0.2,140,1000000,3000,False,50,1000,1]]

levels = [[10,100,100,100,10,0,0],
          [250,85,100,100,30,5,0],
          [200,60,100,100,40,20],
          [150,70,90,100,50,25,10]]

print(game([0,1,2,3,4,5,6],guns,levels[0],0))
pygame.quit()

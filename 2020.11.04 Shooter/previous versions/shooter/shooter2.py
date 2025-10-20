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

class shot:
    def __init__(self,x,y,damage,aoe):
        self.x = x
        self.y = y
        self.aoe = aoe
        self.damage = damage
        s = 10
        self.die = 232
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
    def __init__(self,typ,health):
        self.typ = typ
        self.health = health
        self.max_health = health
        self.animation = 0
        self.animation_timer = 0
        self.y = random.randint(320,700)
        self.x = 800
        self.hit = False
        self.wall = False
        self.damage = 0
        if self.typ == 'swords_man':
            self.speed = random.randint(6,8)
            self.images = [pygame.image.load('swords_man_walking_1.png').convert(),pygame.image.load('swords_man_walking_2.png').convert(),pygame.image.load('swords_man_walking_3.png').convert(),pygame.image.load('swords_man_walking_4.png').convert(),pygame.image.load('swords_man_attacking_1.png').convert(),pygame.image.load('swords_man_attacking_2.png').convert(),pygame.image.load('swords_man_attacking_3.png').convert(),pygame.image.load('swords_man_attacking_4.png').convert(),pygame.image.load('swords_man_damage.png').convert()]
        elif self.typ == 'swords_man_armour':
            self.speed = random.randint(12,15)
            self.images = [pygame.image.load('swords_man_armour_walking_1.png').convert(),pygame.image.load('swords_man_armour_walking_2.png').convert(),pygame.image.load('swords_man_armour_walking_3.png').convert(),pygame.image.load('swords_man_armour_walking_4.png').convert(),pygame.image.load('swords_man_armour_attacking_1.png').convert(),pygame.image.load('swords_man_armour_attacking_2.png').convert(),pygame.image.load('swords_man_armour_attacking_3.png').convert(),pygame.image.load('swords_man_armour_attacking_4.png').convert(),pygame.image.load('swords_man_armour_damage.png').convert()]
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
                    if self.x-self.animation*3+round(self.animation_timer/self.speed*3)<32 and wall != 0:
                        self.x = 32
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
                    self.health-=a.damage
                    if self.health<1:
                        return True
        return False
                
class Gun:
    def __init__(self,gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,num,gun_info):
        self.gun_info = gun_info
        self.mag = mag_size
        self.num = num
        self.rel_sped = rel_sped
        self.rel_timer = -10
        self.set_gun(gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,num)
        self.rel_timer = -10
        self.automatic_delay = 5
        self.curser_pos = [400,400]
        self.curser_slide = [0,0]
        self.curser_kickback_slide = [0,0]
        self.shoot_press = False
    def set_gun(self,gun_typ,mag_size,rel_sped,aim_zoom,aim_normal,aim_back,sites_size,damage,aoe,automatic,kick_back,num):
        temp_rel = self.rel_timer*1.2
        if temp_rel>self.rel_sped: temp_rel = self.rel_sped
        self.gun_typ = gun_typ
        self.mag_size = mag_size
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

    def curser_stuf(self,shoot_holes):
        if self.automatic:
            self.automatic_delay -=1
            if self.automatic_delay < 1:
                self.shoot_press = False
        self.rel_timer-=1
        if self.rel_timer == 0:
            self.mag = self.mag_size
        if pygame.mouse.get_pressed()[0] and not self.shoot_press and self.rel_timer<0:
            shoot_holes = self.shoot(shoot_holes)
            self.shoot_press = True
            self.automatic_delay = 5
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
        return shoot_holes

    def shoot(self,shoot_holes):
        if self.gun_typ == 'Shot Gun':
            for a in range(5):
                shoot_holes.append(shot(round(self.curser_pos[0])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),round(self.curser_pos[1])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),self.damage,self.aoe))
        shoot_holes.append(shot(round(self.curser_pos[0])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),round(self.curser_pos[1])+random.randint(int(-self.shoot_zone),int(self.shoot_zone)),self.damage,self.aoe))
        self.shoot_zone+=self.kick_back
        self.curser_kickback_slide[0]+=random.randint(int(-self.kick_back/10),int(self.kick_back/10))
        self.curser_kickback_slide[1]+=random.randint(-self.kick_back,int(-self.kick_back*0.7))
        self.mag-=1
        if self.mag<1:
            self.rel_timer = self.rel_sped
        return shoot_holes

def rock_gen(h,t):
    detail = 80
    blocks = [[810,h-t],[810,h],[-10,h],[-10,h-t]]
    for a in range(80):
        blocks.append([int(800/detail*a),random.randint(h-t,h-20)])
    return blocks

def main(gun,shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall,wall_health):
    if random.randint(0,100) == 69:
        weight = random.randint(0,100)
        if weight<80:
            enemies.append(enemy('swords_man',20))
        else:
            enemies.append(enemy('swords_man_armour',50))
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
        if a.shot(shoot_holes):
            for b in range(random.randint(8,20)):
                bloods.append(blood(a.x+5,a.y+10))
            kill.append(a)
    for a in kill:
        enemies.remove(a)
    if wall!=0:
        screen.blit(walls_images[wall],(5,275))
    pygame.draw.polygon(screen,(100,100,100),b_rock_map)
    shoot_holes = gun.curser_stuf(shoot_holes)
    pygame.draw.rect(screen,(0,0,0),pygame.Rect(10,50,304,34))
    if wall_health>0:
        pygame.draw.rect(screen,(0,150,0),pygame.Rect(12,52,wall_health/(wall*100)*300,30))
    return shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall_health,done

guns = [['Pistol',12,200,8,20,1.4,100,10,1,False,20],
        ['SMG',30,300,14,25,1,150,8,1,True,8],
        ['Shot Gun',8,600,25,50,2,180,50,1,False,40],
        ['LMG',50,400,8,20,1.2,130,10,1,True,9],
        ['Sniper',4,400,3,12,0.6,80,200,1,False,60],
        ['RPG',2,500,15,40,0.8,120,800,80,False,80],
        ['NUKE',1,2000,30,60,0.2,140,1000000,3000,False,50]]

def game(possible_gun,guns,wall):
    shoot_holes = []
    enemies = []
    bloods = []
    game = 0
    gun_num = 0
    wall_health = wall*100
    done = False
    timee = time.time()
    gun_info = [[guns[a][1],guns[a][2]] for a in range(len(guns))]
    gun = Gun(guns[gun_num][0],guns[gun_num][1],guns[gun_num][2],guns[gun_num][3],guns[gun_num][4],guns[gun_num][5],guns[gun_num][6],guns[gun_num][7],guns[gun_num][8],guns[gun_num][9],guns[gun_num][10],gun_num,gun_info)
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
                        if gun_num == -1:
                            gun_num = len(possible_gun)-1
                        new = True
                    if event.button == 5:
                        gun_num+=1
                        if gun_num == len(possible_gun):
                            gun_num = 0
                        new = True
                    if new: gun.set_gun(guns[possible_gun[gun_num]][0],guns[possible_gun[gun_num]][1],guns[possible_gun[gun_num]][2],guns[possible_gun[gun_num]][3],guns[possible_gun[gun_num]][4],guns[possible_gun[gun_num]][5],guns[possible_gun[gun_num]][6],guns[possible_gun[gun_num]][7],guns[possible_gun[gun_num]][8],guns[possible_gun[gun_num]][9],guns[possible_gun[gun_num]][10],possible_gun[gun_num])
        if pygame.key.get_pressed()[pygame.K_ESCAPE]: done = True
        mpos = pygame.mouse.get_pos()

        if wall_health<0:
            wall = 0
        screen.fill((0,0,255))
        if game == 0:
            shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall_health,done = main(gun,shoot_holes,g_rock_map,b_rock_map,t_rock_map,enemies,bloods,wall,wall_health)
        pygame.display.flip()
        clock.tick(60)
    return round(time.time()-timee)
print(game([0,1,2,3,4,5,6],guns,1))
pygame.quit()

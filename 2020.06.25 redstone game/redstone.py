import pygame,math,random,time,copy
pygame.init()
screen = pygame.display.set_mode((1200, 600),pygame.RESIZABLE)
done = False
clock = pygame.time.Clock()

piston_in_snd = pygame.mixer.Sound('pistonIn.mp3')
piston_out_snd = pygame.mixer.Sound('pistonOut.mp3')

hotbar_r_img = pygame.image.load('hotbar_r.png').convert()
hotbar_r2_img = pygame.image.load('hotbar_r2.png').convert()
hot_bar_select_img = pygame.image.load('hot_bar_select.png').convert()
power_particle_img = pygame.image.load('power_particle.png').convert()
white_concrete_img = pygame.image.load('white_concrete.png').convert()
redstone_block_img = pygame.image.load('redstone_block.png').convert()
slab_img = pygame.image.load('slab.png').convert()
dust_img = pygame.image.load('dust.png').convert()
dust_l_img = pygame.image.load('dust_l.png').convert()
dust_r_img = pygame.image.load('dust_r.png').convert()
dust_lr_img = pygame.image.load('dust_lr.png').convert()
lever_img = pygame.image.load('lever.png').convert()
lever_p_img = pygame.image.load('lever_p.png').convert()
lamp_img = pygame.image.load('lamp.png').convert()
lamp_p_img = pygame.image.load('lamp_p.png').convert()
torch_on_img = pygame.image.load('redstone_torch_on.png').convert()
torch_off_img = pygame.image.load('redstone_torch_off.png').convert()
repeater_base_img = pygame.image.load('repeater_base.png').convert()
repeater_torch_on_img = pygame.image.load('repeater_torch_on.png').convert()
repeater_torch_off_img = pygame.image.load('repeater_torch_off.png').convert()
piston_img = pygame.image.load('piston.png').convert()
piston_extended_img = pygame.image.load('piston_extended.png').convert()
piston_head_img = pygame.image.load('piston_head.png').convert()
piston_sticky_img = pygame.image.load('piston_sticky.png').convert()
piston_head_sticky_img = pygame.image.load('piston_head_sticky.png').convert()
observer_img = pygame.image.load('observer.png').convert()
observer_powered_img = pygame.image.load('observer_powered.png').convert()
noteblock_img = pygame.image.load('noteblock.png').convert()
TNT_img = pygame.image.load('tnt.png').convert()
TNT_E_img = pygame.image.load('tnt_w.png').convert()
explosions_p = [pygame.image.load('explosion 1.png').convert(),pygame.image.load('explosion 2.png').convert(),pygame.image.load('explosion 3.png').convert(),pygame.image.load('explosion 4.png').convert()]
explosions_s = [pygame.mixer.Sound('TNT1.mp3'),pygame.mixer.Sound('TNT2.mp3'),pygame.mixer.Sound('TNT3.mp3')]

for b in range(len(explosions_p)):
    explosions_p[b].set_colorkey((255,255,255))
    
repeater_torch_on_img.set_colorkey((0,0,50))
repeater_torch_on_img.set_colorkey((0,0,50))
hot_bar_select_img.set_colorkey((255,255,255))
dust_img.set_colorkey((255,255,255))
power_particle_img.set_colorkey((255,255,255)) 

def update_around(cords):
    if array[cords[0]+1][cords[1]] != 0 and not array[cords[0]+1][cords[1]].kill:
        array[cords[0]+1][cords[1]].update(array)
    if array[cords[0]][cords[1]+1] != 0 and not array[cords[0]][cords[1]+1].kill:
        array[cords[0]][cords[1]+1].update(array)
    if array[cords[0]-1][cords[1]] != 0 and not array[cords[0]-1][cords[1]].kill:
        array[cords[0]-1][cords[1]].update(array)
    if array[cords[0]][cords[1]-1] != 0 and not array[cords[0]][cords[1]-1].kill:
        array[cords[0]][cords[1]-1].update(array)
        
class tick_keeper:
    def __init__(self):
        self.tick = []
    def add(self,wticks,cords,power):
        if not [wticks,cords,power] in self.tick:
            self.tick.append([wticks,cords,power])
    def tick_update(self,array,powered_particles):
        for a in range(len(self.tick)):
            self.tick[a][0]-=1
        for b in range(len(self.tick)):
            if self.tick[b][0] == 0 and array[self.tick[b][1][0]][self.tick[b][1][1]] != 0 and not array[self.tick[b][1][0]][self.tick[b][1][1]].kill:
                if self.tick[b][2] == False or self.tick[b][2] == True:
                    array[self.tick[b][1][0]][self.tick[b][1][1]].powered = self.tick[b][2]
                elif self.tick[b][2] == 'pise':
                    array[self.tick[b][1][0]][self.tick[b][1][1]].extend()
                elif self.tick[b][2] == 'pisr':
                    array[self.tick[b][1][0]][self.tick[b][1][1]].retract(powered_particles)
                else:
                    array[self.tick[b][1][0]][self.tick[b][1][1]].powered = self.tick[b][2]               
                array[self.tick[b][1][0]][self.tick[b][1][1]].update(array)
                if array[self.tick[b][1][0]][self.tick[b][1][1]]!= 0:    
                    array[self.tick[b][1][0]][self.tick[b][1][1]].update_around(array)
        while len(self.tick)>1 and self.tick[0][0]<1:
            del self.tick[0]
                
class power_particle:
    def __init__(self,cords):
        self.cords = [cords[0],cords[1]]
        self.xc = random.randint(-5,5)
    def moaw(self,x_s,y_s):
        self.cords[0]+=round(self.xc)
        self.cords[1]-=1
        self.xc*=0.9
        screen.blit(power_particle_img,(self.cords[0]-x_s,self.cords[1]-y_s))
        
class particle:
    def __init__(self,image,cords):
        self.image = image
        self.cords = [cords[0],cords[1]]
        self.xc = random.randint(-5,5)
        self.yc = random.randint(-5,5)
    def moaw(self,x_s,y_s):
        self.cords[0]+=round(self.xc)
        self.cords[1]+=round(self.yc)
        self.yc*=0.9
        self.xc*=0.9
        if self.image in explosions_p:
            screen.blit(self.image,(self.cords[0]-x_s,self.cords[1]-y_s))
        else:
            if self.image != slab_img:
                screen.blit(self.image,(self.cords[0]-x_s,self.cords[1]-y_s),(14,28,4,4))
            else:
                screen.blit(self.image,(self.cords[0]-x_s,self.cords[1]-y_s),(0,0,4,4))

class slab:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.image = slab_img
        self.typ = 'slab'
        self.kill = False
        self.movable = 1
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        pass
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)
            
class block:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.powered2 = 0
        self.image = white_concrete_img
        self.typ = 'block'
        self.kill = False
        self.movable = 1
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        n_powered = 0
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'dust' and array[self.cords[0]+1][self.cords[1]].powered>0 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'dust' and array[self.cords[0]-1][self.cords[1]].powered>0 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'dust' and array[self.cords[0]][self.cords[1]-1].powered>0 and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'torch' and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill:
            n_powered = 2
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'lever' and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == -1 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 1 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_powered = 2
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_powered = 2
        if  array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_powered = 2
        if self.powered!=n_powered:
            self.powered = n_powered
            self.update_around(array)
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class TNT:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.powered2 = 0
        self.image = TNT_img
        self.img = self.image
        self.typ = 'block'
        self.kill = False
        self.movable = 1
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.img,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        if self.powered == -2:
            self.img = TNT_E_img
            ticker.add(20,self.cords,-3)
        elif self.powered == -3:
            self.img = TNT_img
            ticker.add(20,self.cords,-4)
        elif self.powered == -4:
            self.img = TNT_E_img
            ticker.add(20,self.cords,-5)
        elif self.powered == -5:
            self.img = TNT_img
            ticker.add(20,self.cords,-6)
        elif self.powered == -6:
            self.img = TNT_E_img
            ticker.add(20,self.cords,-7)
        elif self.powered == -7:
            self.img = TNT_img
            ticker.add(20,self.cords,-8)
        elif self.powered == -8:
            self.img = TNT_E_img
            ticker.add(20,self.cords,-9)
        elif self.powered == -9:
            self.powered = -10
            self.explode()
        if self.powered == 0 and ((array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].powered and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].image != TNT_img and (array[self.cords[0]-1][self.cords[1]].typ == 'block' or array[self.cords[0]-1][self.cords[1]].typ == 'dust' or array[self.cords[0]-1][self.cords[1]].typ == 'lever' or array[self.cords[0]-1][self.cords[1]].typ == 'torch' or (array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].direction == 1) or (array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].direction == 'r'))) or (array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].powered and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].image != TNT_img and (array[self.cords[0]+1][self.cords[1]].typ == 'block' or array[self.cords[0]+1][self.cords[1]].typ == 'dust' or array[self.cords[0]+1][self.cords[1]].typ == 'lever' or array[self.cords[0]+1][self.cords[1]].typ == 'torch' or (array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].direction == -1) or (array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].direction == 'l')))  or (array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].image != TNT_img and (array[self.cords[0]][self.cords[1]+1].typ == 'block' or array[self.cords[0]][self.cords[1]+1].typ == 'lever' or array[self.cords[0]][self.cords[1]+1].typ == 'torch' or(array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].direction == 'u'))) or (array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].image != TNT_img and (array[self.cords[0]][self.cords[1]-1].typ == 'block' or array[self.cords[0]][self.cords[1]-1].typ == 'dust' or array[self.cords[0]][self.cords[1]-1].typ == 'lever' or (array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].direction == 'd')))):
            self.movable = 2
            self.powered = -1
            ticker.add(20,self.cords,-2)
            self.update_around(array)
    def explode(self):
        explosions_s[random.randint(0,2)].play()
        for y in range(-4,5):
            for x in range(-4,5):
                if random.randint(0,round(abs(x*y)/5)) == 0:
                    particles.append(particle(explosions_p[random.randint(0,3)],[(self.cords[0]+x)*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),(self.cords[1]+y)*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
                if random.randint(0,round(abs(x*y)/2)) == 0 and array[self.cords[0]+x][self.cords[1]+y] != 0:
                    if array[self.cords[0]+x][self.cords[1]+y].image == TNT_img and abs(x+y)>0:
                        array[self.cords[0]+x][self.cords[1]+y].movable = 2
                        ticker.add(random.randint(1,15),array[self.cords[0]+x][self.cords[1]+y].cords,-8)
                    else:
                        array[self.cords[0]+x][self.cords[1]+y].kill = True
                        array[self.cords[0]+x][self.cords[1]+y].update_around(array)
                        for a in range(50):
                            particles.append(particle(array[self.cords[0]+x][self.cords[1]+y].image,[array[self.cords[0]+x][self.cords[1]+y].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[self.cords[0]+x][self.cords[1]+y].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
                        array[self.cords[0]+x][self.cords[1]+y] = 0
                    
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class redstone_block:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 2
        self.image = redstone_block_img
        self.typ = 'block'
        self.kill = False
        self.movable = 1
        self.powered2 = 15
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        pass
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)

class lamp:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.image = lamp_img
        self.image_2 = lamp_p_img
        self.typ = 'block'
        self.kill = False
        self.active = False
        self.movable = 1
        self.powered2 = 0
    def draw(self,x_s,y_s,powered_particles):
        if self.powered > 0 or self.active:
            screen.blit(pygame.transform.scale(self.image_2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        n_powered = 0
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'dust' and array[self.cords[0]+1][self.cords[1]].powered>0 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'dust' and array[self.cords[0]-1][self.cords[1]].powered>0 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'dust' and array[self.cords[0]][self.cords[1]-1].powered>0 and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'torch' and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill:
            n_powered = 2
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'lever' and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == -1 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 1 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_powered = 2
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_powered = 2
        if  array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_powered = 2
        if (array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].powered and not array[self.cords[0]-1][self.cords[1]].kill and (array[self.cords[0]-1][self.cords[1]].typ == 'block' or array[self.cords[0]-1][self.cords[1]].typ == 'dust' or array[self.cords[0]-1][self.cords[1]].typ == 'lever' or array[self.cords[0]-1][self.cords[1]].typ == 'torch' or (array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].direction == 1) or (array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].direction == 'r'))) or (array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].powered and not array[self.cords[0]+1][self.cords[1]].kill and (array[self.cords[0]+1][self.cords[1]].typ == 'block' or array[self.cords[0]+1][self.cords[1]].typ == 'dust' or array[self.cords[0]+1][self.cords[1]].typ == 'lever' or array[self.cords[0]+1][self.cords[1]].typ == 'torch' or (array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].direction == -1) or (array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].direction == 'l')))  or (array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill and (array[self.cords[0]][self.cords[1]+1].typ == 'block' or array[self.cords[0]][self.cords[1]+1].typ == 'lever' or array[self.cords[0]][self.cords[1]+1].typ == 'torch' or(array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].direction == 'd'))) or (array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill and (array[self.cords[0]][self.cords[1]-1].typ == 'block' or array[self.cords[0]][self.cords[1]-1].typ == 'dust' or array[self.cords[0]][self.cords[1]-1].typ == 'lever' or (array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].direction == 'd'))):
            if not self.active:
                self.active = True
                self.update_around(array)
        else:
            if self.active:
                self.active = False
                self.update_around(array)
        if self.powered!=n_powered:
            if n_powered == 0:
                ticker.add(4,self.cords,0)
            else:
                self.powered = n_powered
                self.update_around(array)
        if self.powered>0:
            self.powered2 = 15
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class noteblock:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.powered2 = 0
        self.image = noteblock_img
        self.typ = 'block'
        self.kill = False
        self.active = False
        self.movable = 1
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        n_powered = 0
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'dust' and array[self.cords[0]+1][self.cords[1]].powered>0 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'dust' and array[self.cords[0]-1][self.cords[1]].powered>0 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'dust' and array[self.cords[0]][self.cords[1]-1].powered>0 and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'torch' and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill:
            n_powered = 2
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'lever' and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == -1 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 1 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_powered = 2
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_powered = 2
        if  array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_powered = 2
        if (array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].powered and not array[self.cords[0]-1][self.cords[1]].kill and (array[self.cords[0]-1][self.cords[1]].typ == 'block' or array[self.cords[0]-1][self.cords[1]].typ == 'dust' or array[self.cords[0]-1][self.cords[1]].typ == 'lever' or array[self.cords[0]-1][self.cords[1]].typ == 'torch' or (array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].direction == 1) or (array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].direction == 'r'))) or (array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].powered and not array[self.cords[0]+1][self.cords[1]].kill and (array[self.cords[0]+1][self.cords[1]].typ == 'block' or array[self.cords[0]+1][self.cords[1]].typ == 'dust' or array[self.cords[0]+1][self.cords[1]].typ == 'lever' or array[self.cords[0]+1][self.cords[1]].typ == 'torch' or (array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].direction == -1) or (array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].direction == 'l')))  or (array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill and (array[self.cords[0]][self.cords[1]+1].typ == 'block' or array[self.cords[0]][self.cords[1]+1].typ == 'lever' or array[self.cords[0]][self.cords[1]+1].typ == 'torch' or(array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].direction == 'd'))) or (array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill and (array[self.cords[0]][self.cords[1]-1].typ == 'block' or array[self.cords[0]][self.cords[1]-1].typ == 'dust' or array[self.cords[0]][self.cords[1]-1].typ == 'lever' or (array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].direction == 'd'))):
            if not self.active:
                self.active = True
                self.update_around(array)
        else:
            if self.active:
                self.active = False
                self.update_around(array)
        if self.powered!=n_powered:
            if n_powered == 0:
                self.powered = n_powered
                self.update_around(array)
            else:
                self.powered = n_powered
                self.update_around(array)
        if self.powered>0:
            self.powered2 = 15
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
            
class dust:
    def __init__(self,cords):
        self.cords = cords
        self.image = dust_img
        self.imagel = dust_l_img
        self.imager = dust_r_img
        self.imagelr = dust_lr_img
        self.typ = 'dust'
        self.powered = 0
        self.powered2 = 0
        self.kill = False
        self.movable = 0
        self.connections = [False,False,False,False]
    def draw(self,x_s,y_s,powered_particles):
        if self.powered>0 and random.randint(0,50-self.powered*3) == 0:
            powered_particles.append(power_particle((self.cords[0]*screen.get_width()/40+random.randint(0,screen.get_width()/40),(self.cords[1]*screen.get_height()/20)+screen.get_height()/20*0.9)))
        if self.connections[0]:
            if self.connections[1]:
                screen.blit(pygame.transform.scale(self.imagelr,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
            else:
                screen.blit(pygame.transform.scale(self.imagel,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            if self.connections[1]:
                screen.blit(pygame.transform.scale(self.imager,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
            else:
                screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        n_powered = -30
        if (array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and ((array[self.cords[0]+1][self.cords[1]].typ == 'block' and array[self.cords[0]+1][self.cords[1]].powered == 2) or (array[self.cords[0]+1][self.cords[1]].typ == 'lever' and array[self.cords[0]+1][self.cords[1]].powered == True) or (array[self.cords[0]+1][self.cords[1]].typ == 'dust' and array[self.cords[0]+1][self.cords[1]].powered>1) or (array[self.cords[0]+1][self.cords[1]].typ == 'torch' and array[self.cords[0]+1][self.cords[1]].powered))):
            if array[self.cords[0]+1][self.cords[1]].typ == 'dust':
                if self.powered<array[self.cords[0]+1][self.cords[1]].powered:
                    if n_powered<array[self.cords[0]+1][self.cords[1]].powered:
                        n_powered = array[self.cords[0]+1][self.cords[1]].powered-1
            else:
                n_powered = 15
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and ((array[self.cords[0]-1][self.cords[1]].typ == 'block' and array[self.cords[0]-1][self.cords[1]].powered == 2) or (array[self.cords[0]-1][self.cords[1]].typ == 'lever' and array[self.cords[0]-1][self.cords[1]].powered == True) or (array[self.cords[0]-1][self.cords[1]].typ == 'dust' and array[self.cords[0]-1][self.cords[1]].powered>1) or (array[self.cords[0]-1][self.cords[1]].typ == 'torch' and array[self.cords[0]-1][self.cords[1]].powered)):
            if array[self.cords[0]-1][self.cords[1]].typ == 'dust':
                if self.powered<array[self.cords[0]-1][self.cords[1]].powered:
                    if n_powered<array[self.cords[0]-1][self.cords[1]].powered:
                        n_powered = array[self.cords[0]-1][self.cords[1]].powered-1
            else:
                n_powered = 15
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and (array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].powered == True and array[self.cords[0]+1][self.cords[1]].direction == -1) and array[self.cords[0]+1][self.cords[1]].powered2>n_powered:
            n_powered = array[self.cords[0]+1][self.cords[1]].powered2-1
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and (array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].powered == True and array[self.cords[0]-1][self.cords[1]].direction == 1) and array[self.cords[0]-1][self.cords[1]].powered2>n_powered:
            n_powered = array[self.cords[0]-1][self.cords[1]].powered2-1
            
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].powered == 2:
            n_powered = 15
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and ((array[self.cords[0]][self.cords[1]-1].typ == 'torch' and array[self.cords[0]][self.cords[1]-1].powered == True) or (array[self.cords[0]][self.cords[1]-1].typ == 'block' and array[self.cords[0]][self.cords[1]-1].powered == 2)):
            n_powered = 15
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_powered = 15
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_powered = 15
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_powered = 15
        if  array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_powered = 15
        if array[self.cords[0]-1][self.cords[1]-1] != 0 and array[self.cords[0]-1][self.cords[1]-1].typ == 'dust' and not array[self.cords[0]-1][self.cords[1]-1].kill and (array[self.cords[0]][self.cords[1]-1] == 0 or array[self.cords[0]][self.cords[1]-1].typ != 'block' or array[self.cords[0]][self.cords[1]-1].kill):
            self.connections[0] = True
        else:
            self.connections[0] = False
        if array[self.cords[0]+1][self.cords[1]-1] != 0 and array[self.cords[0]+1][self.cords[1]-1].typ == 'dust' and not array[self.cords[0]+1][self.cords[1]-1].kill and (array[self.cords[0]][self.cords[1]-1] == 0 or array[self.cords[0]][self.cords[1]-1].typ != 'block' or array[self.cords[0]][self.cords[1]-1].kill):
            self.connections[1] = True
        else:
            self.connections[1] = False
        if array[self.cords[0]-1][self.cords[1]+1] != 0 and array[self.cords[0]-1][self.cords[1]+1].typ == 'dust' and not array[self.cords[0]-1][self.cords[1]+1].kill and (array[self.cords[0]-1][self.cords[1]] == 0 or array[self.cords[0]-1][self.cords[1]].typ != 'block' or array[self.cords[0]-1][self.cords[1]].kill):
            self.connections[2] = True
        else:
            self.connections[2] = False
        if array[self.cords[0]+1][self.cords[1]+1] != 0 and array[self.cords[0]+1][self.cords[1]+1].typ == 'dust' and not array[self.cords[0]+1][self.cords[1]+1].kill and (array[self.cords[0]+1][self.cords[1]] == 0 or array[self.cords[0]+1][self.cords[1]].typ != 'block' or array[self.cords[0]+1][self.cords[1]].kill):
            self.connections[3] = True
        else:
            self.connections[3] = False

        if self.connections[0] and array[self.cords[0]-1][self.cords[1]-1].powered>1 and n_powered<array[self.cords[0]-1][self.cords[1]-1].powered and self.powered<array[self.cords[0]-1][self.cords[1]-1].powered and array[self.cords[0]-1][self.cords[1]].typ != 'slab':
            n_powered = array[self.cords[0]-1][self.cords[1]-1].powered - 1
        if self.connections[1] and array[self.cords[0]+1][self.cords[1]-1].powered>1 and n_powered<array[self.cords[0]+1][self.cords[1]-1].powered and self.powered<array[self.cords[0]+1][self.cords[1]-1].powered and array[self.cords[0]+1][self.cords[1]].typ != 'slab':
            n_powered = array[self.cords[0]+1][self.cords[1]-1].powered - 1
        if self.connections[2] and array[self.cords[0]-1][self.cords[1]+1].powered>1 and n_powered<array[self.cords[0]-1][self.cords[1]+1].powered and self.powered<array[self.cords[0]-1][self.cords[1]+1].powered:
            n_powered = array[self.cords[0]-1][self.cords[1]+1].powered - 1
        if self.connections[3] and array[self.cords[0]+1][self.cords[1]+1].powered>1 and n_powered<array[self.cords[0]+1][self.cords[1]+1].powered and self.powered<array[self.cords[0]+1][self.cords[1]+1].powered:
            n_powered = array[self.cords[0]+1][self.cords[1]+1].powered - 1
            
        if n_powered != -30:
            if n_powered>self.powered:
                self.powered = n_powered
                self.update_around(array)
        elif self.powered != 0:
            self.powered = 0
            self.update_around(array)
        self.powered2 = self.powered
        if array[self.cords[0]][self.cords[1]+1] == 0 or array[self.cords[0]][self.cords[1]+1].kill:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
                
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
            
        if array[self.cords[0]+1][self.cords[1]+1] != 0 and not array[self.cords[0]+1][self.cords[1]+1].kill and array[self.cords[0]+1][self.cords[1]+1].typ == 'dust':
            array[self.cords[0]+1][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]+1] != 0 and not array[self.cords[0]-1][self.cords[1]+1].kill and array[self.cords[0]-1][self.cords[1]+1].typ == 'dust':
            array[self.cords[0]-1][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]-1] != 0 and not array[self.cords[0]-1][self.cords[1]-1].kill and array[self.cords[0]-1][self.cords[1]-1].typ == 'dust':
            array[self.cords[0]-1][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]-1] != 0 and not array[self.cords[0]+1][self.cords[1]-1].kill and array[self.cords[0]+1][self.cords[1]-1].typ == 'dust':
            array[self.cords[0]+1][self.cords[1]-1].update(array)
            
class lever:
    def __init__(self,cords):
        self.cords = cords
        self.powered = False
        self.image = lever_img
        self.image_2 = lever_p_img
        self.typ = 'lever'
        self.kill = False
        self.movable = 0
    def draw(self,x_s,y_s,powered_particles):
        if self.powered and random.randint(0,10) == 0:
            powered_particles.append(power_particle((self.cords[0]*screen.get_width()/40+random.randint(0,screen.get_width()/40),(self.cords[1]*screen.get_height()/20)+screen.get_height()/20*0.9)))
        if not self.powered:
            screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(self.image_2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def flick(self,array):
        if self.powered == False:
            self.powered = True
        else:
            self.powered = False
        self.update(array)
        self.update_around(array)
    def update(self,array):
        if array[self.cords[0]][self.cords[1]+1] == 0 or array[self.cords[0]][self.cords[1]+1].kill:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class torch:
    def __init__(self,cords):
        self.cords = cords
        self.powered = True
        self.image = torch_on_img
        self.image_2 = torch_off_img
        self.typ = 'torch'
        self.kill = False
        self.movable = 0
        if array[self.cords[0]][self.cords[1]+1] != 0 and (array[self.cords[0]][self.cords[1]+1].typ == 'block' or array[self.cords[0]][self.cords[1]+1].typ == 'slab' or array[self.cords[0]][self.cords[1]+1].typ == 'observer'):
            self.placement = 'd'
            self.blockonoloc = [0,1]
        elif array[self.cords[0]+1][self.cords[1]] != 0 and (array[self.cords[0]+1][self.cords[1]].typ == 'block' or array[self.cords[0]+1][self.cords[1]].typ == 'observer'):
            self.placement = 'r'
            self.blockonoloc = [1,0]
            self.image = pygame.transform.rotate(self.image,20)
            self.image_2 = pygame.transform.rotate(self.image_2,20)
        elif array[self.cords[0]-1][self.cords[1]] != 0 and (array[self.cords[0]-1][self.cords[1]].typ == 'block' or array[self.cords[0]-1][self.cords[1]].typ == 'observer'):
            self.placement = 'l'
            self.blockonoloc = [-1,0]
            self.image = pygame.transform.rotate(self.image,-20)
            self.image_2 = pygame.transform.rotate(self.image_2,-20)
    def draw(self,x_s,y_s,powered_particles):
        if self.powered and random.randint(0,10) == 0:
            powered_particles.append(power_particle((self.cords[0]*screen.get_width()/40+random.randint(0,screen.get_width()/40),self.cords[1]*screen.get_height()/20+screen.get_height()*0.9)))
        if self.powered:
            screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(self.image_2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    
    def update(self,array):  
        if array[self.cords[0]+self.blockonoloc[0]][self.cords[1]+self.blockonoloc[1]] != 0 and array[self.cords[0]+self.blockonoloc[0]][self.cords[1]+self.blockonoloc[1]].powered>0:
            if self.powered == True:
                ticker.add(4,self.cords,False)
        else:
            if self.powered == False:
                ticker.add(4,self.cords,True)
        if array[self.cords[0]+self.blockonoloc[0]][self.cords[1]+self.blockonoloc[1]] == 0 or array[self.cords[0]+self.blockonoloc[0]][self.cords[1]+self.blockonoloc[1]].kill:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class repeater:
    def __init__(self,cords):
        self.cords = cords
        self.powered = False
        self.image = repeater_base_img
        self.image_on = repeater_torch_on_img
        self.image_off = repeater_torch_off_img
        self.typ = 'repeater'
        self.kill = False
        self.delay = 1
        self.direction = -1
        self.movable = 0
        self.powered2 = 0
    def draw(self,x_s,y_s,powered_particles):
        if self.powered and random.randint(0,10) == 0:
            powered_particles.append(power_particle((self.cords[0]*screen.get_width()/40+random.randint(0,screen.get_width()/40),(self.cords[1]*screen.get_height()/20)+screen.get_height()/20*0.9)))
        if self.direction == -1:
            screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.flip(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),True,False),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        if self.powered:
            if self.direction == -1:
                screen.blit(self.image_on,((self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s)))
                screen.blit(self.image_on,((self.cords[0]*screen.get_width()/40-x_s+self.delay*4+4,self.cords[1]*screen.get_height()/20-y_s)))
            else:
                screen.blit(self.image_on,((self.cords[0]*screen.get_width()/40-x_s+20,self.cords[1]*screen.get_height()/20-y_s)))
                screen.blit(self.image_on,((self.cords[0]*screen.get_width()/40-x_s+(12-(self.delay*4-4)),self.cords[1]*screen.get_height()/20-y_s)))
        else:
            if self.direction == -1:
                screen.blit(self.image_off,((self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s)))
                screen.blit(self.image_off,((self.cords[0]*screen.get_width()/40-x_s+self.delay*4+4,self.cords[1]*screen.get_height()/20-y_s)))
            else:
                screen.blit(self.image_off,((self.cords[0]*screen.get_width()/40-x_s+20,self.cords[1]*screen.get_height()/20-y_s)))
                screen.blit(self.image_off,((self.cords[0]*screen.get_width()/40-x_s+(12-(self.delay*4-4)),self.cords[1]*screen.get_height()/20-y_s)))
        return powered_particles
    def flick(self,array):
        self.delay+=1
        if self.delay == 5:
            self.delay = 1
        self.update(array)
        self.update_around(array)
    def rotate(self,array):
        if self.direction == 1:
            self.direction = -1
        else:
            self.direction = 1
        self.update(array)
        self.update_around(array)
    def update(self,array):
        if array[self.cords[0]-self.direction][self.cords[1]] != 0 and array[self.cords[0]-self.direction][self.cords[1]].powered and not array[self.cords[0]-self.direction][self.cords[1]].kill:
            if self.powered == False:
                ticker.add(4*self.delay,self.cords,True)
        else:
            if self.powered == True:
                ticker.add(4*self.delay,self.cords,False)
        if self.powered:
            self.powered2 = 15
        else:
            self.powered2 = 0
        if array[self.cords[0]][self.cords[1]+1] == 0 or array[self.cords[0]][self.cords[1]+1].kill:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)

class comparitor:
    def __init__(self,cords):
        self.cords = cords
        self.powered = 0
        self.powered2 = 0
        self.image = repeater_base_img
        self.image_on = repeater_torch_on_img
        self.image_off = repeater_torch_off_img
        self.typ = 'repeater'
        self.delay = 1
        self.kill = False
        self.direction = -1
        self.movable = 0
    def draw(self,x_s,y_s,powered_particles):
        if self.powered and random.randint(0,10) == 0:
            powered_particles.append(power_particle((self.cords[0]*screen.get_width()/40+random.randint(0,screen.get_width()/40),(self.cords[1]*screen.get_height()/20)+screen.get_height()/20*0.9)))
        if self.direction == -1:
            screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.flip(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),True,False),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        if self.powered:
            if self.direction == -1:
                screen.blit(self.image_on,(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s))
                screen.blit(self.image_on,(self.cords[0]*screen.get_width()/40-x_s+4,self.cords[1]*screen.get_height()/20-y_s))
            else:
                screen.blit(self.image_on,(self.cords[0]*screen.get_width()/40-x_s+20,self.cords[1]*screen.get_height()/20-y_s))
                screen.blit(self.image_on,(self.cords[0]*screen.get_width()/40-x_s+12,self.cords[1]*screen.get_height()/20-y_s))
        else:
            if self.direction == -1:
                screen.blit(self.image_off,(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s))
                screen.blit(self.image_off,(self.cords[0]*screen.get_width()/40-x_s+4,self.cords[1]*screen.get_height()/20-y_s))
            else:
                screen.blit(self.image_off,(self.cords[0]*screen.get_width()/40-x_s+20,self.cords[1]*screen.get_height()/20-y_s))
                screen.blit(self.image_off,(self.cords[0]*screen.get_width()/40-x_s+12,self.cords[1]*screen.get_height()/20-y_s))
        return powered_particles
    def flick(self,array):
        self.delay+=1
        if self.delay == 5:
            self.delay = 1
        self.update(array)
        self.update_around(array)
    def rotate(self,array):
        if self.direction == 1:
            self.direction = -1
        else:
            self.direction = 1
        self.update(array)
        self.update_around(array)
    def update(self,array):
        npower = 0
        if array[self.cords[0]-self.direction][self.cords[1]] != 0 and array[self.cords[0]-self.direction][self.cords[1]].powered and not array[self.cords[0]-self.direction][self.cords[1]].kill and (array[self.cords[0]-self.direction][self.cords[1]].typ == 'dust' or array[self.cords[0]-self.direction][self.cords[1]].typ == 'block' or (array[self.cords[0]-self.direction][self.cords[1]].typ == 'repeater' and array[self.cords[0]-self.direction][self.cords[1]].direction == self.direction*-1)):
            if self.powered < array[self.cords[0]-self.direction][self.cords[1]].powered2:
                npower = array[self.cords[0]-self.direction][self.cords[1]].powered2
        if array[self.cords[0]-self.direction][self.cords[1]] != 0 and not array[self.cords[0]-self.direction][self.cords[1]].kill and array[self.cords[0]-self.direction][self.cords[1]].powered and (array[self.cords[0]-self.direction][self.cords[1]].typ == 'torch' or (array[self.cords[0]-self.direction][self.cords[1]].typ == 'observer' and (array[self.cords[0]-self.direction][self.cords[1]].direction == 'l' or array[self.cords[0]-self.direction][self.cords[1]].direction == 'r'))):
            npower = 15
        if npower != self.powered:
            self.powered2 = npower
            if self.powered2>0:
                self.powered = 1
            else:
                self.powered = 0
            self.update_around(array)
        if array[self.cords[0]][self.cords[1]+1] == 0 or array[self.cords[0]][self.cords[1]+1].kill:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)


class observer:
    def __init__(self,cords):
        self.cords = cords
        self.powered = False
        self.image = observer_img
        self.image2 = observer_powered_img
        self.typ = 'observer'
        self.kill = False
        self.movable = 1
        self.direction = 'u'
        self.move_store = []
        self.select()
    def draw(self,x_s,y_s,powered_particles):
        if self.move_store != []:
            self.move_store[0]-=1
            if self.move_store[0] == 4:
                if self.cords == self.move_store[1]:
                    self.powered = True
                    self.select()
                    self.update(array)
                    self.update_around(array)
                else:
                    self.move_store = []
            elif self.move_store[0] == 0:
                if self.cords == self.move_store[1]:
                    self.powered = False
                    self.select()
                    self.update(array)
                    self.update_around(array)
                self.move_store = []
        if self.direction == 'r':
            img = pygame.transform.rotate(self.image,-90)
            img2 = pygame.transform.rotate(self.image2,-90)
        elif self.direction == 'd':
            img = pygame.transform.rotate(self.image,180)
            img2 = pygame.transform.rotate(self.image2,180)
        elif self.direction == 'l':
            img = pygame.transform.rotate(self.image,90)
            img2 = pygame.transform.rotate(self.image2,90)
        else:
            img = self.image
            img2 = self.image2
        if self.powered:
            screen.blit(pygame.transform.scale(img2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(img,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        if self.select_check():
            self.select()
            if self.move_store == []:
                self.move_store = [8,self.cords.copy()]
    def select(self):
        if self.direction == 'u':
            dirthing = [0,1]
        elif self.direction == 'r':
            dirthing = [-1,0]
        elif self.direction == 'd':
            dirthing = [0,-1]
        elif self.direction == 'l':
            dirthing = [1,0]
        if array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]] == 0:
            self.selected = 0
        else:
            self.selected = []
            self.selected.append(self.cords)
            self.selected.append(self.direction)
            self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].typ)
            if array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].typ != 'block':
                self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].powered)
            self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].kill)
            self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].cords)
            try: self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].direction)
            except: pass
            try: self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].active)
            except: pass
            try: self.selected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].delay)
            except: pass
    def select_check(self):
        if self.direction == 'u':
            dirthing = [0,1]
        elif self.direction == 'r':
            dirthing = [-1,0]
        elif self.direction == 'd':
            dirthing = [0,-1]
        elif self.direction == 'l':
            dirthing = [1,0]
        if array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]] == 0:
            nselected = 0
        else:
            nselected = []
            nselected.append(self.cords)
            nselected.append(self.direction)
            nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].typ)
            if array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].typ != 'block':
                nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].powered)
            nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].kill)
            nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].cords)
            try: nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].direction)
            except: pass
            try: nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].active)
            except: pass
            try: nselected.append(array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].delay)
            except: pass
        if self.selected == nselected:
            return False
        else:
            return True
    def rotate(self,array):
        if self.direction == 'u':
            self.direction = 'r'
        elif self.direction == 'r':
            self.direction = 'd'
        elif self.direction == 'd':
            self.direction = 'l'
        else:
            self.direction = 'u'
        self.update(array)
        self.update_around(array)   
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ != 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ != 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ != 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ != 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill and array[self.cords[0]+1][self.cords[1]].typ == 'piston':
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill and array[self.cords[0]][self.cords[1]+1].typ == 'piston':
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill and array[self.cords[0]-1][self.cords[1]].typ == 'piston':
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill and array[self.cords[0]][self.cords[1]-1].typ == 'piston':
            array[self.cords[0]][self.cords[1]-1].update(array)
            
class piston:
    def __init__(self,cords):
        self.cords = cords
        self.powered = False
        self.image = piston_img
        self.image_2 = piston_extended_img
        self.typ = 'piston'
        self.kill = False
        self.direction = 'u'
        self.movable = 1
        self.poweredtb = 'n'
        self.move_store = []
    def draw(self,x_s,y_s,powered_particles):
        if self.move_store != []:
            self.move_store[0]-=1
            if self.move_store[0] == 0:
                if self.move_store[1] == self.cords:
                    if self.move_store[2] == 'pisr':
                        self.retract(powered_particles)
                    else:
                        self.extend()
                else:
                    self.poweredtb= 'n'
                    self.update(array)
                    if self.move_store != []:
                        if self.poweredtb == 'True':
                            self.extend()
                        elif self.poweredtb == 'False':
                            self.retract(powered_particles)
                self.move_store = []
                self.poweredtb = 'n'
        if self.direction == 'r':
            img = pygame.transform.rotate(self.image,-90)
            img2 = pygame.transform.rotate(self.image_2,-90)
        elif self.direction == 'd':
            img = pygame.transform.rotate(self.image,180)
            img2 = pygame.transform.rotate(self.image_2,180)
        elif self.direction == 'l':
            img = pygame.transform.rotate(self.image,90)
            img2 = pygame.transform.rotate(self.image_2,90)
        else:
            img = self.image
            img2 = self.image_2
        if self.powered:
            screen.blit(pygame.transform.scale(img2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(img,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def rotate(self,array):
        if self.direction == 'u':
            self.direction = 'r'
        elif self.direction == 'r':
            self.direction = 'd'
        elif self.direction == 'd':
            self.direction = 'l'
        else:
            self.direction = 'u'
        self.update(array)
        self.update_around(array)
    def update(self,array):
        n_power = False
        if self.direction != 'l' and array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].powered and not array[self.cords[0]-1][self.cords[1]].kill and not (array[self.cords[0]-1][self.cords[1]].typ == 'piston' or array[self.cords[0]-1][self.cords[1]].typ == 'observer'):
            n_power = True
        if self.direction != 'd' and array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill and not (array[self.cords[0]][self.cords[1]+1].typ == 'piston' or array[self.cords[0]][self.cords[1]+1].typ == 'dust' or array[self.cords[0]][self.cords[1]+1].typ == 'repeater' or array[self.cords[0]][self.cords[1]+1].typ == 'observer'):
            n_power = True
        if self.direction != 'r' and array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].powered and not array[self.cords[0]+1][self.cords[1]].kill and not (array[self.cords[0]+1][self.cords[1]].typ == 'piston' or array[self.cords[0]+1][self.cords[1]].typ == 'observer'):
            n_power = True
        if self.direction != 'u' and array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill and not (array[self.cords[0]][self.cords[1]-1].typ == 'piston' or array[self.cords[0]][self.cords[1]-1].typ == 'repeater' or array[self.cords[0]][self.cords[1]-1].typ == 'observer'):
            n_power = True
        if self.direction != 'l' and array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_power = True
        if self.direction != 'd' and array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_power = True
        if self.direction != 'r' and array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_power = True
        if self.direction != 'u' and array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_power = True
        if array[self.cords[0]-1][self.cords[1]-1] != 0 and ((array[self.cords[0]-1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]-1].direction == 1 and array[self.cords[0]-1][self.cords[1]-1].powered) or array[self.cords[0]-1][self.cords[1]-1].typ == 'redstone_block' or (array[self.cords[0]-1][self.cords[1]-1].typ == 'block' and array[self.cords[0]-1][self.cords[1]-1].powered>0) or (array[self.cords[0]-1][self.cords[1]-1].typ == 'torch' and array[self.cords[0]-1][self.cords[1]-1].powered)):
            n_power = True
        if array[self.cords[0]+1][self.cords[1]-1] != 0 and ((array[self.cords[0]+1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]-1].direction == -1 and array[self.cords[0]+1][self.cords[1]-1].powered) or array[self.cords[0]+1][self.cords[1]-1].typ == 'redstone_block' or (array[self.cords[0]+1][self.cords[1]-1].typ == 'block' and array[self.cords[0]+1][self.cords[1]-1].powered>0) or (array[self.cords[0]+1][self.cords[1]-1].typ == 'torch' and array[self.cords[0]+1][self.cords[1]-1].powered)):
            n_power = True
        if array[self.cords[0]][self.cords[1]-2] != 0 and (array[self.cords[0]][self.cords[1]-2].typ == 'redstone_block' or (array[self.cords[0]][self.cords[1]-2].typ == 'block' and array[self.cords[0]][self.cords[1]-2].powered>0)):
            n_power = True
        if self.powered and not n_power and self.poweredtb != 'False':
            self.move_store = ([4,self.cords.copy(),'pisr'])
            self.poweredtb = 'False'
            self.update_around(array)
        elif not self.powered and n_power and self.poweredtb != 'True':
            self.move_store = ([4,self.cords.copy(),'pise'])
            self.poweredtb = 'True'
            self.update_around(array)
        if self.powered:
            if self.direction == 'r': td = [1,0]
            elif self.direction == 'd': td = [0,1]
            elif self.direction == 'l': td = [-1,0]
            elif self.direction == 'u': td = [0,-1]
            if array[self.cords[0]+td[0]][self.cords[1]+td[1]] == 0 or array[self.cords[0]+td[0]][self.cords[1]+td[1]].kill == True:
                self.kill = True
                self.update_around(array)
                array[self.cords[0]][self.cords[1]] = 0
                for a in range(50):
                    particles.append(particle(self.image,(self.cords[0]*32+random.randint(0,32),self.cords[1]*32+random.randint(0,32))))
        
    def retract(self,powered_particles):
        piston_in_snd.play()
        self.powered = False
        self.poweredtb = 'n'
        self.movable = 1
        if self.direction == 'u':
            array[self.cords[0]][self.cords[1]-1] = 0
        if self.direction == 'r':
            array[self.cords[0]+1][self.cords[1]] = 0
        if self.direction == 'd':
            array[self.cords[0]][self.cords[1]+1] = 0
        if self.direction == 'l':
            array[self.cords[0]-1][self.cords[1]] = 0
        self.update_around(array)
    def extend(self):
        if self.direction == 'u':
            dirthing = [0,-1]
        elif self.direction == 'r':
            dirthing = [1,0]
        elif self.direction == 'd':
            dirthing = [0,1]
        elif self.direction == 'l':
            dirthing = [-1,0]
        pushable = False
        self.poweredtb = 'n'
        b = 0
        for a in range(1,14):
            try:
                if array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]] == 0 or array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]].movable == 0:
                    pushable = True
                    b = a-1
                    break
                elif array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]].movable == 2:
                    break
            except:
                break
        if a == 14:
            b = 14
        if pushable:
            piston_out_snd.play()
            self.movable = 2
            self.powered = True
            to_update = []

            pos = 0
            prev_temp = piston_head([self.cords[0]+1*dirthing[0],self.cords[1]+1*dirthing[1]],False,self.direction)
            while b>pos:
                pos+=1
                temp = array[self.cords[0]+pos*dirthing[0]][self.cords[1]+pos*dirthing[1]]
                temp.cords[1] += dirthing[1]
                temp.cords[0] += dirthing[0]
                array[self.cords[0]+pos*dirthing[0]][self.cords[1]+pos*dirthing[1]] = prev_temp
                prev_temp = temp
                to_update.append([self.cords[0]+pos*dirthing[0],self.cords[1]+pos*dirthing[1]])
            pos+=1
            array[self.cords[0]+pos*dirthing[0]][self.cords[1]+pos*dirthing[1]] = prev_temp
            to_update.append([self.cords[0]+pos*dirthing[0],self.cords[1]+pos*dirthing[1]])
                

            
##            if b > 0:
##                t1 = (array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]])
##                t1.cords[1]+=dirthing[1]
##                t1.cords[0]+=dirthing[0]
##            array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]] = piston_head([self.cords[0]+1*dirthing[0],self.cords[1]+1*dirthing[1]],False,self.direction)
##            array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].update_around(array)
##            to_update.append([self.cords[0]+1*dirthing[0],self.cords[1]+1*dirthing[1]])
##            if b>1:
##                t2 = (array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]])
##                t2.cords[1]+=dirthing[1]
##                t2.cords[0]+=dirthing[0]
##                array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]] = (t1)
##                to_update.append([self.cords[0]+2*dirthing[0],self.cords[1]+2*dirthing[1]])
##                if b>2:
##                    t3 = (array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]])
##                    t3.cords[1]+=dirthing[1]
##                    t3.cords[0]+=dirthing[0]
##                    array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]] = (t2)
##                    to_update.append([self.cords[0]+3*dirthing[0],self.cords[1]+3*dirthing[1]])
##                    if b>3:
##                        t4 = (array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]])
##                        t4.cords[1]+=dirthing[1]
##                        t4.cords[0]+=dirthing[0]
##                        array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]] = (t3)
##                        to_update.append([self.cords[0]+4*dirthing[0],self.cords[1]+4*dirthing[1]])
##                        if b>4:
##                            t5 = (array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]])
##                            t5.cords[1]+=dirthing[1]
##                            t5.cords[0]+=dirthing[0]
##                            array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]] = (t4)
##                            to_update.append([self.cords[0]+5*dirthing[0],self.cords[1]+5*dirthing[1]])
##                            if b>5:
##                                t6 = (array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]])
##                                t6.cords[1]+=dirthing[1]
##                                t6.cords[0]+=dirthing[0]
##                                array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]] = (t5)
##                                to_update.append([self.cords[0]+6*dirthing[0],self.cords[1]+6*dirthing[1]])
##                                if b>6:
##                                    t7 = (array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]])
##                                    t7.cords[1]+=dirthing[1]
##                                    t7.cords[0]+=dirthing[0]
##                                    array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]] = (t6)
##                                    to_update.append([self.cords[0]+7*dirthing[0],self.cords[1]+7*dirthing[1]])
##                                    if b>7:
##                                        t8 = (array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]])
##                                        t8.cords[1]+=dirthing[1]
##                                        t8.cords[0]+=dirthing[0]
##                                        array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]] = (t7)
##                                        to_update.append([self.cords[0]+8*dirthing[0],self.cords[1]+8*dirthing[1]])
##                                        if b>8:
##                                            t9 = (array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]])
##                                            t9.cords[1]+=dirthing[1]
##                                            t9.cords[0]+=dirthing[0]
##                                            array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]] = (t8)
##                                            to_update.append([self.cords[0]+9*dirthing[0],self.cords[1]+9*dirthing[1]])
##                                            if b>9:
##                                                t10 = (array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]])
##                                                t10.cords[1]+=dirthing[1]
##                                                t10.cords[0]+=dirthing[0]
##                                                array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]] = (t9)
##                                                to_update.append([self.cords[0]+10*dirthing[0],self.cords[1]+10*dirthing[1]])
##                                                if b>10:
##                                                    t11 = (array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]])
##                                                    t11.cords[1]+=dirthing[1]
##                                                    t11.cords[0]+=dirthing[0]
##                                                    array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]] = (t10)
##                                                    to_update.append([self.cords[0]+11*dirthing[0],self.cords[1]+11*dirthing[1]])
##                                                    if b>11:
##                                                        t12 = (array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]])
##                                                        t12.cords[1]+=dirthing[1]
##                                                        t12.cords[0]+=dirthing[0]
##                                                        array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]] = (t11)
##                                                        to_update.append([self.cords[0]+12*dirthing[0],self.cords[1]+12*dirthing[1]])
##                                                        if b>12:
##                                                            t13 = (array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]])
##                                                            t13.cords[1]+=dirthing[1]
##                                                            t13.cords[0]+=dirthing[0]
##                                                            array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]] = (t12)
##                                                            to_update.append([self.cords[0]+13*dirthing[0],self.cords[1]+13*dirthing[1]])
##                                                        else:
##                                                            array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]] = (t12)
##                                                            to_update.append([self.cords[0]+13*dirthing[0],self.cords[1]+13*dirthing[1]])
##                                                    else:
##                                                        array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]] = (t11)
##                                                        to_update.append([self.cords[0]+12*dirthing[0],self.cords[1]+12*dirthing[1]])
##                                                else:
##                                                    array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]] = (t10)
##                                                    to_update.append([self.cords[0]+11*dirthing[0],self.cords[1]+11*dirthing[1]])
##                                            else:
##                                                array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]] = (t9)
##                                                to_update.append([self.cords[0]+10*dirthing[0],self.cords[1]+10*dirthing[1]])
##                                        else:
##                                            array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]] = (t8)
##                                            to_update.append([self.cords[0]+9*dirthing[0],self.cords[1]+9*dirthing[1]])
##                                    else:
##                                        array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]] = (t7)
##                                        to_update.append([self.cords[0]+8*dirthing[0],self.cords[1]+8*dirthing[1]])
##                                else:
##                                    array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]] = (t6)
##                                    to_update.append([self.cords[0]+7*dirthing[0],self.cords[1]+7*dirthing[1]])
##                            else:
##                                array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]] = (t5)
##                                to_update.append([self.cords[0]+6*dirthing[0],self.cords[1]+6*dirthing[1]])
##                        else:
##                            array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]] = (t4)
##                            to_update.append([self.cords[0]+5*dirthing[0],self.cords[1]+5*dirthing[1]])
##                    else:
##                        array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]] = (t3)
##                        to_update.append([self.cords[0]+4*dirthing[0],self.cords[1]+4*dirthing[1]])
##                else:
##                    array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]] = (t2)
##                    to_update.append([self.cords[0]+3*dirthing[0],self.cords[1]+3*dirthing[1]])
##            elif b == 1:
##                array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]] = (t1)
##                to_update.append([self.cords[0]+2*dirthing[0],self.cords[1]+2*dirthing[1]])
            self.update_around(array)
            for a in to_update:
                if a!=0:
                    array[a[0]][a[1]].update(array)
                    array[a[0]][a[1]].update_around(array)
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)

class sticky_piston:
    def __init__(self,cords):
        self.cords = cords
        self.powered = False
        self.image = piston_sticky_img
        self.image_2 = piston_extended_img
        self.typ = 'piston'
        self.kill = False
        self.direction = 'u'
        self.movable = 1
        self.pushpull = 'push'
        self.poweredtb = 'False'
        self.last_extended = 10
        self.move_store = []
    def draw(self,x_s,y_s,powered_particles):
        self.last_extended+=1
        if self.move_store != []:
            self.move_store[0]-=1
            if self.move_store[0] == 0:
                if self.move_store[1] == self.cords:
                    if self.move_store[2] == 'pisr':
                        self.retract(powered_particles)
                    else:
                        self.extend()
                else:
                    self.poweredtb= 'n'
                    self.update(array)
                    if self.move_store != []:
                        if self.poweredtb == 'True':
                            self.extend()
                        elif self.poweredtb == 'False':
                            self.retract(powered_particles)
                self.move_store = []
                self.poweredtb = 'n'
        if self.direction == 'r':
            img = pygame.transform.rotate(self.image,-90)
            img2 = pygame.transform.rotate(self.image_2,-90)
        elif self.direction == 'd':
            img = pygame.transform.rotate(self.image,180)
            img2 = pygame.transform.rotate(self.image_2,180)
        elif self.direction == 'l':
            img = pygame.transform.rotate(self.image,90)
            img2 = pygame.transform.rotate(self.image_2,90)
        else:
            img = self.image
            img2 = self.image_2
        if self.powered:
            screen.blit(pygame.transform.scale(img2,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        else:
            screen.blit(pygame.transform.scale(img,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def rotate(self,array):
        if self.direction == 'u':
            self.direction = 'r'
        elif self.direction == 'r':
            self.direction = 'd'
        elif self.direction == 'd':
            self.direction = 'l'
        else:
            self.direction = 'u'
        self.update(array)
        self.update_around(array)
    def update(self,array):
        n_power = False
        if self.direction != 'l' and array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].powered and not array[self.cords[0]-1][self.cords[1]].kill and not (array[self.cords[0]-1][self.cords[1]].typ == 'piston' or array[self.cords[0]-1][self.cords[1]].typ == 'observer'):
            n_power = True
        if self.direction != 'd' and array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill and not (array[self.cords[0]][self.cords[1]+1].typ == 'piston' or array[self.cords[0]][self.cords[1]+1].typ == 'dust' or array[self.cords[0]][self.cords[1]+1].typ == 'repeater' or array[self.cords[0]][self.cords[1]+1].typ == 'observer'):
            n_power = True
        if self.direction != 'r' and array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].powered and not array[self.cords[0]+1][self.cords[1]].kill and not (array[self.cords[0]+1][self.cords[1]].typ == 'piston' or array[self.cords[0]+1][self.cords[1]].typ == 'observer'):
            n_power = True
        if self.direction != 'u' and array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill and not (array[self.cords[0]][self.cords[1]-1].typ == 'piston' or array[self.cords[0]][self.cords[1]-1].typ == 'repeater' or array[self.cords[0]][self.cords[1]-1].typ == 'observer'):
            n_power = True
        if self.direction != 'l' and array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'observer' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 'r':
            n_power = True
        if self.direction != 'd' and array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'observer' and array[self.cords[0]][self.cords[1]+1].powered and array[self.cords[0]][self.cords[1]+1].direction == 'u':
            n_power = True
        if self.direction != 'r' and array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'observer' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == 'l':
            n_power = True
        if self.direction != 'u' and array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'observer' and array[self.cords[0]][self.cords[1]-1].powered and array[self.cords[0]][self.cords[1]-1].direction == 'd':
            n_power = True
        if array[self.cords[0]-1][self.cords[1]-1] != 0 and (array[self.cords[0]-1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]-1].direction == 1 and array[self.cords[0]-1][self.cords[1]-1].powered):
            n_power = True
        if array[self.cords[0]+1][self.cords[1]-1] != 0 and (array[self.cords[0]+1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]-1].direction == -1 and array[self.cords[0]+1][self.cords[1]-1].powered):
            n_power = True
        if array[self.cords[0]-1][self.cords[1]-1] != 0 and ((array[self.cords[0]-1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]-1].direction == 1 and array[self.cords[0]-1][self.cords[1]-1].powered) or array[self.cords[0]-1][self.cords[1]-1].typ == 'redstone_block' or (array[self.cords[0]-1][self.cords[1]-1].typ == 'block' and array[self.cords[0]-1][self.cords[1]-1].powered>0) or (array[self.cords[0]-1][self.cords[1]-1].typ == 'torch' and array[self.cords[0]-1][self.cords[1]-1].powered)):
            n_power = True
        if array[self.cords[0]+1][self.cords[1]-1] != 0 and ((array[self.cords[0]+1][self.cords[1]-1].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]-1].direction == -1 and array[self.cords[0]+1][self.cords[1]-1].powered) or array[self.cords[0]+1][self.cords[1]-1].typ == 'redstone_block' or (array[self.cords[0]+1][self.cords[1]-1].typ == 'block' and array[self.cords[0]+1][self.cords[1]-1].powered>0) or (array[self.cords[0]+1][self.cords[1]-1].typ == 'torch' and array[self.cords[0]+1][self.cords[1]-1].powered)):
            n_power = True
        if array[self.cords[0]][self.cords[1]-2] != 0 and (array[self.cords[0]][self.cords[1]-2].typ == 'redstone_block' or (array[self.cords[0]][self.cords[1]-2].typ == 'block' and array[self.cords[0]][self.cords[1]-2].powered>0)):
            n_power = True
        if self.powered and not n_power and self.poweredtb != 'False':
            #print('retract request',self.cords)
            self.move_store = ([4,self.cords.copy(),'pisr'])
            self.poweredtb = 'False'
            self.update_around(array)
        elif not self.powered and n_power and self.poweredtb != 'True':
            #print('power request',self.cords)
            self.move_store = ([4,self.cords.copy(),'pise'])
            self.poweredtb = 'True'
            self.update_around(array)
        if self.powered:
            if self.direction == 'r': td = [1,0]
            elif self.direction == 'd': td = [0,1]
            elif self.direction == 'l': td = [-1,0]
            elif self.direction == 'u': td = [0,-1]
            if array[self.cords[0]+td[0]][self.cords[1]+td[1]] == 0 or array[self.cords[0]+td[0]][self.cords[1]+td[1]].kill == True:
                self.kill = True
                self.update_around(array)
                array[self.cords[0]][self.cords[1]] = 0
                for a in range(50):
                    particles.append(particle(self.image,(self.cords[0]*32+random.randint(0,32),self.cords[1]*32+random.randint(0,32))))
            
    def retract(self,powered_particles):
        piston_in_snd.play()
        pull_block = False
        if self.last_extended < 5:
            self.since_move = 0
            if self.pushpull == 'push':
                self.poweredtb = 'n'
                self.powered = False
                self.movable = 1
                if self.direction == 'u':
                    array[self.cords[0]][self.cords[1]-1] = 0
                if self.direction == 'r':
                    array[self.cords[0]+1][self.cords[1]] = 0
                if self.direction == 'd':
                    array[self.cords[0]][self.cords[1]+1] = 0
                if self.direction == 'l':
                    array[self.cords[0]-1][self.cords[1]] = 0
                self.update_around(array)
            else:
                pull_block = True
        else:
            pull_block = True
        if pull_block:
            self.since_move = 0
            self.poweredtb = 'n'
            self.powered = False
            self.movable = 1
            if self.direction == 'u':
                array[self.cords[0]][self.cords[1]-1] = 0
                if array[self.cords[0]][self.cords[1]-2] != 0 and array[self.cords[0]][self.cords[1]-2].movable != 2:
                    array[self.cords[0]][self.cords[1]-1] = array[self.cords[0]][self.cords[1]-2]
                    array[self.cords[0]][self.cords[1]-1].cords[1]+=1
                    array[self.cords[0]][self.cords[1]-2] = 0
                    array[self.cords[0]][self.cords[1]-1].update_around(array)
            elif self.direction == 'r':
                array[self.cords[0]+1][self.cords[1]] = 0
                if array[self.cords[0]+2][self.cords[1]] != 0 and array[self.cords[0]+2][self.cords[1]].movable != 2:
                    array[self.cords[0]+1][self.cords[1]] = array[self.cords[0]+2][self.cords[1]]
                    array[self.cords[0]+1][self.cords[1]].cords[0]-=1
                    array[self.cords[0]+2][self.cords[1]] = 0
                    array[self.cords[0]+1][self.cords[1]].update_around(array)
            elif self.direction == 'd':
                array[self.cords[0]][self.cords[1]+1] = 0
                if array[self.cords[0]][self.cords[1]+2] != 0 and array[self.cords[0]][self.cords[1]+2].movable != 2:
                    array[self.cords[0]][self.cords[1]+1] = array[self.cords[0]][self.cords[1]+2]
                    array[self.cords[0]][self.cords[1]+1].cords[1]-=1
                    array[self.cords[0]][self.cords[1]+2] = 0
                    array[self.cords[0]][self.cords[1]+1].update_around(array)
            elif self.direction == 'l':
                array[self.cords[0]-1][self.cords[1]] = 0
                if array[self.cords[0]-2][self.cords[1]] != 0 and array[self.cords[0]-2][self.cords[1]].movable != 2:
                    array[self.cords[0]-1][self.cords[1]] = array[self.cords[0]-2][self.cords[1]]
                    array[self.cords[0]-1][self.cords[1]].cords[0]+=1
                    array[self.cords[0]-2][self.cords[1]] = 0
                    array[self.cords[0]-1][self.cords[1]].update_around(array)
            self.update_around(array)
    def extend(self):
        self.since_move = 0
        self.last_extended = 0
        self.poweredtb = 'n'
        if self.direction == 'u':
            dirthing = [0,-1]
        elif self.direction == 'r':
            dirthing = [1,0]
        elif self.direction == 'd':
            dirthing = [0,1]
        elif self.direction == 'l':
            dirthing = [-1,0]
        if array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]] == 0:
            self.pushpull = 'pull'
        else:
            self.pushpull = 'push'
        pushable = False
        b = 0
        for a in range(1,14):
            try:
                if array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]] == 0 or array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]].movable == 0:
                    pushable = True
                    b = a-1
                    break
                elif array[self.cords[0]+a*dirthing[0]][self.cords[1]+a*dirthing[1]].movable == 2:
                    break
            except:
                break
        if a == 14:
            b = 14
        if pushable:
            piston_out_snd.play()
            self.movable = 2
            self.powered = True
            to_update = []
            if b > 0:
                t1 = (array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]])
                t1.cords[1]+=dirthing[1]
                t1.cords[0]+=dirthing[0]
            array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]] = piston_head([self.cords[0]+1*dirthing[0],self.cords[1]+1*dirthing[1]],True,self.direction)
            array[self.cords[0]+1*dirthing[0]][self.cords[1]+1*dirthing[1]].update_around(array)
            to_update.append([self.cords[0]+1*dirthing[0],self.cords[1]+1*dirthing[1]])
            if b>1:
                t2 = (array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]])
                t2.cords[1]+=dirthing[1]
                t2.cords[0]+=dirthing[0]
                array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]] = (t1)
                to_update.append([self.cords[0]+2*dirthing[0],self.cords[1]+2*dirthing[1]])
                if b>2:
                    t3 = (array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]])
                    t3.cords[1]+=dirthing[1]
                    t3.cords[0]+=dirthing[0]
                    array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]] = (t2)
                    to_update.append([self.cords[0]+3*dirthing[0],self.cords[1]+3*dirthing[1]])
                    if b>3:
                        t4 = (array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]])
                        t4.cords[1]+=dirthing[1]
                        t4.cords[0]+=dirthing[0]
                        array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]] = (t3)
                        to_update.append([self.cords[0]+4*dirthing[0],self.cords[1]+4*dirthing[1]])
                        if b>4:
                            t5 = (array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]])
                            t5.cords[1]+=dirthing[1]
                            t5.cords[0]+=dirthing[0]
                            array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]] = (t4)
                            to_update.append([self.cords[0]+5*dirthing[0],self.cords[1]+5*dirthing[1]])
                            if b>5:
                                t6 = (array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]])
                                t6.cords[1]+=dirthing[1]
                                t6.cords[0]+=dirthing[0]
                                array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]] = (t5)
                                to_update.append([self.cords[0]+6*dirthing[0],self.cords[1]+6*dirthing[1]])
                                if b>6:
                                    t7 = (array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]])
                                    t7.cords[1]+=dirthing[1]
                                    t7.cords[0]+=dirthing[0]
                                    array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]] = (t6)
                                    to_update.append([self.cords[0]+7*dirthing[0],self.cords[1]+7*dirthing[1]])
                                    if b>7:
                                        t8 = (array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]])
                                        t8.cords[1]+=dirthing[1]
                                        t8.cords[0]+=dirthing[0]
                                        array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]] = (t7)
                                        to_update.append([self.cords[0]+8*dirthing[0],self.cords[1]+8*dirthing[1]])
                                        if b>8:
                                            t9 = (array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]])
                                            t9.cords[1]+=dirthing[1]
                                            t9.cords[0]+=dirthing[0]
                                            array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]] = (t8)
                                            to_update.append([self.cords[0]+9*dirthing[0],self.cords[1]+9*dirthing[1]])
                                            if b>9:
                                                t10 = (array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]])
                                                t10.cords[1]+=dirthing[1]
                                                t10.cords[0]+=dirthing[0]
                                                array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]] = (t9)
                                                to_update.append([self.cords[0]+10*dirthing[0],self.cords[1]+10*dirthing[1]])
                                                if b>10:
                                                    t11 = (array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]])
                                                    t11.cords[1]+=dirthing[1]
                                                    t11.cords[0]+=dirthing[0]
                                                    array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]] = (t10)
                                                    to_update.append([self.cords[0]+11*dirthing[0],self.cords[1]+11*dirthing[1]])
                                                    if b>11:
                                                        t12 = (array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]])
                                                        t12.cords[1]+=dirthing[1]
                                                        t12.cords[0]+=dirthing[0]
                                                        array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]] = (t11)
                                                        to_update.append([self.cords[0]+12*dirthing[0],self.cords[1]+12*dirthing[1]])
                                                        if b>12:
                                                            t13 = (array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]])
                                                            t13.cords[1]+=dirthing[1]
                                                            t13.cords[0]+=dirthing[0]
                                                            array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]] = (t12)
                                                            to_update.append([self.cords[0]+13*dirthing[0],self.cords[1]+13*dirthing[1]])
                                                        else:
                                                            array[self.cords[0]+13*dirthing[0]][self.cords[1]+13*dirthing[1]] = (t12)
                                                            to_update.append([self.cords[0]+13*dirthing[0],self.cords[1]+13*dirthing[1]])
                                                    else:
                                                        array[self.cords[0]+12*dirthing[0]][self.cords[1]+12*dirthing[1]] = (t11)
                                                        to_update.append([self.cords[0]+12*dirthing[0],self.cords[1]+12*dirthing[1]])
                                                else:
                                                    array[self.cords[0]+11*dirthing[0]][self.cords[1]+11*dirthing[1]] = (t10)
                                                    to_update.append([self.cords[0]+11*dirthing[0],self.cords[1]+11*dirthing[1]])
                                            else:
                                                array[self.cords[0]+10*dirthing[0]][self.cords[1]+10*dirthing[1]] = (t9)
                                                to_update.append([self.cords[0]+10*dirthing[0],self.cords[1]+10*dirthing[1]])
                                        else:
                                            array[self.cords[0]+9*dirthing[0]][self.cords[1]+9*dirthing[1]] = (t8)
                                            to_update.append([self.cords[0]+9*dirthing[0],self.cords[1]+9*dirthing[1]])
                                    else:
                                        array[self.cords[0]+8*dirthing[0]][self.cords[1]+8*dirthing[1]] = (t7)
                                        to_update.append([self.cords[0]+8*dirthing[0],self.cords[1]+8*dirthing[1]])
                                else:
                                    array[self.cords[0]+7*dirthing[0]][self.cords[1]+7*dirthing[1]] = (t6)
                                    to_update.append([self.cords[0]+7*dirthing[0],self.cords[1]+7*dirthing[1]])
                            else:
                                array[self.cords[0]+6*dirthing[0]][self.cords[1]+6*dirthing[1]] = (t5)
                                to_update.append([self.cords[0]+6*dirthing[0],self.cords[1]+6*dirthing[1]])
                        else:
                            array[self.cords[0]+5*dirthing[0]][self.cords[1]+5*dirthing[1]] = (t4)
                            to_update.append([self.cords[0]+5*dirthing[0],self.cords[1]+5*dirthing[1]])
                    else:
                        array[self.cords[0]+4*dirthing[0]][self.cords[1]+4*dirthing[1]] = (t3)
                        to_update.append([self.cords[0]+4*dirthing[0],self.cords[1]+4*dirthing[1]])
                else:
                    array[self.cords[0]+3*dirthing[0]][self.cords[1]+3*dirthing[1]] = (t2)
                    to_update.append([self.cords[0]+3*dirthing[0],self.cords[1]+3*dirthing[1]])
            elif b == 1:
                array[self.cords[0]+2*dirthing[0]][self.cords[1]+2*dirthing[1]] = (t1)
                to_update.append([self.cords[0]+2*dirthing[0],self.cords[1]+2*dirthing[1]])
            self.update_around(array)
            for a in to_update:
                if a!= 0:
                    array[a[0]][a[1]].update(array)
                    array[a[0]][a[1]].update_around(array)
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)
        
            
class piston_head:
    def __init__(self,cords,s,d):
        self.cords = cords
        self.powered = False
        self.powerish = False
        if s:
            self.image = piston_head_sticky_img
        else:
            self.image = piston_head_img
        if d == 'r':
            self.image = pygame.transform.rotate(self.image,-90)
        elif d == 'd':
            self.image = pygame.transform.rotate(self.image,180)
        elif d == 'l':
            self.image = pygame.transform.rotate(self.image,90)
        self.d = d
        self.typ = 'head'
        self.kill = False
        self.movable = 2
    def draw(self,x_s,y_s,powered_particles):
        screen.blit(pygame.transform.scale(self.image,(round(screen.get_width()/40),round(screen.get_height()/20))),(self.cords[0]*screen.get_width()/40-x_s,self.cords[1]*screen.get_height()/20-y_s,screen.get_width()/40-1,screen.get_height()/20-1))
        return powered_particles
    def update(self,array):
        n_powered = 0
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'dust' and array[self.cords[0]+1][self.cords[1]].powered>0 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'dust' and array[self.cords[0]-1][self.cords[1]].powered>0 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'dust' and array[self.cords[0]][self.cords[1]-1].powered>0 and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 1
        if array[self.cords[0]][self.cords[1]+1] != 0 and array[self.cords[0]][self.cords[1]+1].typ == 'torch' and array[self.cords[0]][self.cords[1]+1].powered and not array[self.cords[0]][self.cords[1]+1].kill:
            n_powered = 2
        if array[self.cords[0]][self.cords[1]-1] != 0 and array[self.cords[0]][self.cords[1]-1].typ == 'lever' and array[self.cords[0]][self.cords[1]-1].powered and not array[self.cords[0]][self.cords[1]-1].kill:
            n_powered = 2
        if array[self.cords[0]+1][self.cords[1]] != 0 and array[self.cords[0]+1][self.cords[1]].typ == 'repeater' and array[self.cords[0]+1][self.cords[1]].powered and array[self.cords[0]+1][self.cords[1]].direction == -1 and not array[self.cords[0]+1][self.cords[1]].kill:
            n_powered = 2
        if array[self.cords[0]-1][self.cords[1]] != 0 and array[self.cords[0]-1][self.cords[1]].typ == 'repeater' and array[self.cords[0]-1][self.cords[1]].powered and array[self.cords[0]-1][self.cords[1]].direction == 1 and not array[self.cords[0]-1][self.cords[1]].kill:
            n_powered = 2
        if self.powerish!=n_powered:
            self.powerish = n_powered
            self.update_around(array)
        if self.d == 'r': td = [-1,0]
        elif self.d == 'd': td = [0,-1]
        elif self.d == 'l': td = [1,0]
        elif self.d == 'u': td = [0,1]
        if array[self.cords[0]+td[0]][self.cords[1]+td[1]] == 0 or array[self.cords[0]+td[0]][self.cords[1]+td[1]].kill == True:
            self.kill = True
            self.update_around(array)
            array[self.cords[0]][self.cords[1]] = 0
            for a in range(50):
                particles.append(particle(self.image,[array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20))]))
    def update_around(self,array):
        if array[self.cords[0]+1][self.cords[1]] != 0 and not array[self.cords[0]+1][self.cords[1]].kill:
            array[self.cords[0]+1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]+1] != 0 and not array[self.cords[0]][self.cords[1]+1].kill:
            array[self.cords[0]][self.cords[1]+1].update(array)
        if array[self.cords[0]-1][self.cords[1]] != 0 and not array[self.cords[0]-1][self.cords[1]].kill:
            array[self.cords[0]-1][self.cords[1]].update(array)
        if array[self.cords[0]][self.cords[1]-1] != 0 and not array[self.cords[0]][self.cords[1]-1].kill:
            array[self.cords[0]][self.cords[1]-1].update(array)

            
screen_sx = 60
screen_sy = 32
speed = 10
array = []
for x in range(screen_sx):
    array.append([])
    for y in range(screen_sy):
        array[x].append(0)

x_scroll = 0
y_scroll = 0
b_pre = False
lf_pre = False
r_pre = False
insta_place = True
hot_bar_select = 1
hotbar_level = 1
particles = []
powered_particles = []
ticker = tick_keeper()
hot_selector_delay = 0

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4: hot_bar_select -= 1
            if event.button == 5: hot_bar_select += 1
    screen.fill((0, 0, 100))
    mprs = pygame.mouse.get_pressed()
    mpos = pygame.mouse.get_pos()
    kprs = pygame.key.get_pressed()
    if kprs[pygame.K_1]: hot_bar_select = 1
    elif kprs[pygame.K_2]: hot_bar_select = 2
    elif kprs[pygame.K_3]: hot_bar_select = 3
    elif kprs[pygame.K_4]: hot_bar_select = 4
    elif kprs[pygame.K_5]: hot_bar_select = 5
    elif kprs[pygame.K_6]: hot_bar_select = 6
    elif kprs[pygame.K_7]: hot_bar_select = 7
    elif kprs[pygame.K_8]: hot_bar_select = 8
    elif kprs[pygame.K_9]: hot_bar_select = 9
    elif kprs[pygame.K_0]: hot_bar_select = 10
    if kprs[pygame.K_DOWN] and hotbar_level<1: hotbar_level+=1
    elif kprs[pygame.K_UP] and hotbar_level>0: hotbar_level-=1
    hot_selector_delay+=1
    if hot_selector_delay>8:
        t_hot_bar_select = hot_bar_select
        if kprs[pygame.K_LEFT]: hot_bar_select -= 1
        elif kprs[pygame.K_RIGHT]: hot_bar_select += 1
        if hot_bar_select > 7 and hotbar_level == 1:
            hotbar_level -= 1
            hot_bar_select = 1
        elif hot_bar_select > 10 and hotbar_level == 0:
            hotbar_level = 1
            hot_bar_select = 1
        elif hot_bar_select < 1 and hotbar_level == 0:
            hotbar_level = 1
            hot_bar_select = 7
        elif hot_bar_select < 1 and hotbar_level == 1:
            hotbar_level = 0
            hot_bar_select = 10
        if hot_bar_select != t_hot_bar_select:
            hot_selector_delay = 0
        
    
    
    
    if kprs[pygame.K_s] and y_scroll<screen_sy*32-800-speed:
        y_scroll+=speed
    if kprs[pygame.K_w] and y_scroll>0:
        y_scroll-=speed
    if kprs[pygame.K_d] and x_scroll<screen_sx*32-1000-speed:
        x_scroll+=speed
    if kprs[pygame.K_a] and x_scroll>0:
        x_scroll-=speed
    arx = round((mpos[0]+x_scroll)/(screen.get_width()/40)-0.5)
    ary = round((mpos[1]+y_scroll)/(screen.get_height()/20)-0.5)
    if mprs[2] and not b_pre:
        if hot_bar_select == 1 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = block([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 2 and hotbar_level == 0 and (array[arx][ary+1]!=0 and (array[arx][ary+1].typ == 'block' or array[arx][ary+1].typ == 'slab' or array[arx][ary+1].typ == 'observer')) and array[arx][ary] == 0:
            array[arx][ary] = dust([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 3 and hotbar_level == 0 and (array[arx][ary+1]!=0 and (array[arx][ary+1].typ == 'block' or array[arx][ary+1].typ == 'slab' or array[arx][ary+1].typ == 'observer')) and array[arx][ary] == 0:
            array[arx][ary] = lever([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
            lf_pre = True
        elif hot_bar_select == 4 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = lamp([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 5 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = slab([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 6 and hotbar_level == 0 and ((array[arx][ary+1]!=0 and (array[arx][ary+1].typ == 'block' or array[arx][ary+1].typ == 'slab' or array[arx][ary+1].typ == 'observer')) or (array[arx-1][ary]!=0 and array[arx-1][ary].typ == 'block') or (array[arx+1][ary]!=0 and array[arx+1][ary].typ == 'block')) and array[arx][ary] == 0:
            array[arx][ary] = torch([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 7 and hotbar_level == 0 and (array[arx][ary+1]!=0 and (array[arx][ary+1].typ == 'block' or array[arx][ary+1].typ == 'slab' or array[arx][ary+1].typ == 'observer')) and array[arx][ary] == 0:
            array[arx][ary] = repeater([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
            lf_pre = True
        elif hot_bar_select == 8 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = redstone_block([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 9 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = piston([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 10 and hotbar_level == 0 and array[arx][ary] == 0:
            array[arx][ary] = sticky_piston([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 1 and hotbar_level == 1 and array[arx][ary] == 0:
            array[arx][ary] = observer([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 2 and hotbar_level == 1 and array[arx][ary] == 0:
            array[arx][ary] = noteblock([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 4 and hotbar_level == 1 and (array[arx][ary] == 0 and (array[arx][ary+1].typ == 'block' or array[arx][ary+1].typ == 'slab' or array[arx][ary+1].typ == 'observer')) and array[arx][ary] == 0:
            array[arx][ary] = comparitor([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif hot_bar_select == 5 and hotbar_level == 1 and array[arx][ary] == 0:
            array[arx][ary] = TNT([arx,ary])
            array[arx][ary].update(array)
            array[arx][ary].update_around(array)
        elif array[arx][ary] != 0 and (array[arx][ary].typ == 'lever' or array[arx][ary].typ == 'repeater') and not lf_pre:
            array[arx][ary].flick(array)
            lf_pre = True
        b_pre = True
    elif mprs[0] and array[arx][ary] != 0 and not b_pre:
        array[arx][ary].kill = True
        array[arx][ary].update_around(array)
        for a in range(50):
            particles.append(particle(array[arx][ary].image,(array[arx][ary].cords[0]*round(screen.get_width()/40)+random.randint(0,round(screen.get_width()/40)),array[arx][ary].cords[1]*round(screen.get_height()/20)+random.randint(0,round(screen.get_height()/20)))))
        array[arx][ary] = 0
        b_pre = True
    if not r_pre and kprs[pygame.K_r] and array[arx][ary] != 0 and (array[arx][ary].typ == 'repeater' or array[arx][ary].typ == 'piston' or array[arx][ary].typ == 'observer') and not array[arx][ary].powered:
        array[arx][ary].rotate(array)
        r_pre = True
    ticker.tick_update(array,powered_particles)
    for x in range(len(array)):
        for y in range(len(array[x])):
            if array[x][y] == 0:
                pygame.draw.rect(screen,(0,0,50),pygame.Rect(x*screen.get_width()/40-x_scroll,y*screen.get_height()/20-y_scroll,screen.get_width()/40-1,screen.get_height()/20-1))
            else:
                powered_particles = array[x][y].draw(x_scroll,y_scroll,powered_particles)
    for q in particles:
        q.moaw(x_scroll,y_scroll)
    for q in range(len(particles)):
        if random.randint(0,20) == 0:
            del particles[random.randint(0,len(particles)-1)]
    for q in powered_particles:
        q.moaw(x_scroll,y_scroll)
    for q in range(len(powered_particles)):
        if random.randint(0,20) == 0:
            del powered_particles[0]
    screen.blit(pygame.transform.scale(hotbar_r_img,(round(screen.get_width()*0.9),round(screen.get_height()/10))),(round(screen.get_width()/20),round(screen.get_height()/16*13)))
    screen.blit(pygame.transform.scale(hot_bar_select_img,(round(screen.get_width()/19),round(screen.get_height()/10))),(round(screen.get_width()/19)*(hot_bar_select+(hotbar_level*10)),round(screen.get_height()/16*13)))
    if (b_pre and not mprs[0] and not mprs[2]) or insta_place:
        b_pre = False
    if lf_pre and not mprs[2]:
        lf_pre = False
    if r_pre and not kprs[pygame.K_r]:
        r_pre = False
    pygame.display.flip()
    clock.tick(40)
pygame.quit()

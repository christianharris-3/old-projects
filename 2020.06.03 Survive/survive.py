import pygame,math,time,random
pygame.init()
screen = pygame.display.set_mode((1000, 800))
done = False

map_img = pygame.image.load('map.png').convert()
home_img = pygame.image.load('home.png').convert()
map2_img = pygame.image.load('map2.png').convert()
home2_img = pygame.image.load('home2.png').convert()
house_img = pygame.image.load('house.png').convert()
house_with_furnace_img = pygame.image.load('house_with_furnace.png').convert()
inventry_img = pygame.image.load('inventry.png').convert()
crafting_img = pygame.image.load('crafting.png').convert()
furnace_back_img = pygame.image.load('furnace_back.png').convert()
hot_bar_img = pygame.image.load('hot_bar.png').convert()
full_heart_img = pygame.image.load('full_heart.png').convert()
half_heart_img = pygame.image.load('half_heart.png').convert()
empty_heart_img = pygame.image.load('empty_heart.png').convert()
full_hunger_img = pygame.image.load('full_hunger.png').convert()
half_hunger_img = pygame.image.load('half_hunger.png').convert()
empty_hunger_img = pygame.image.load('empty_hunger.png').convert()
main_map_img = pygame.image.load('main_map.png').convert()
forest_img = pygame.image.load('forest.png').convert()
cave_img = pygame.image.load('cave.png').convert()
cave_wall_stone_img = pygame.image.load('cave_wall_stone.png').convert()
cave_wall_coal_img = pygame.image.load('cave_wall_coal.png').convert()
cave_wall_iron_img = pygame.image.load('cave_wall_iron.png').convert()
cave_wall_diamond_img = pygame.image.load('cave_wall_diamond.png').convert()
hot_bar_select_img = pygame.image.load('hot_bar_select.png').convert()

stone_img = pygame.image.load('stone.png').convert()
coal_ore_img = pygame.image.load('coal_ore.png').convert()
iron_ore_img = pygame.image.load('iron_ore.png').convert()
diamond_ore_img = pygame.image.load('diamond_ore.png').convert()
iron_pieces_img = pygame.image.load('iron_pieces.png').convert()
iron_ingot_img = pygame.image.load('iron_ingot.png').convert()
coal_img = pygame.image.load('coal.png').convert()
diamond_img = pygame.image.load('diamond.png').convert()
dirt_img = pygame.image.load('dirt.png').convert()
grass_img = pygame.image.load('grass.png').convert()
wood_img = pygame.image.load('wood.png').convert()
planks_img = pygame.image.load('planks.png').convert()
furnace_img = pygame.image.load('furnace.png').convert()
stick_img = pygame.image.load('stick.png').convert()
sheeps_blood_img = pygame.image.load('sheeps_blood.png').convert()
sheep_meat_img = pygame.image.load('sheep_meat_raw.png').convert()
sheep_meat_cooked_img = pygame.image.load('sheep_meat_cooked.png').convert()

wood_pick_img = pygame.image.load('wood_pick.png').convert()
wood_axe_img = pygame.image.load('wood_axe.png').convert()
wood_shovel_img = pygame.image.load('wood_shovel.png').convert()
wood_sword_img = pygame.image.load('wood_sword.png').convert()
wood_hammer_img = pygame.image.load('wood_hammer.png').convert()
stone_pick_img = pygame.image.load('stone_pick.png').convert()
stone_axe_img = pygame.image.load('stone_axe.png').convert()
stone_shovel_img = pygame.image.load('stone_shovel.png').convert()
stone_sword_img = pygame.image.load('stone_sword.png').convert()
stone_hammer_img = pygame.image.load('stone_hammer.png').convert()
iron_pick_img = pygame.image.load('iron_pick.png').convert()
iron_axe_img = pygame.image.load('iron_axe.png').convert()
iron_shovel_img = pygame.image.load('iron_shovel.png').convert()
iron_sword_img = pygame.image.load('iron_sword.png').convert()
iron_hammer_img = pygame.image.load('iron_hammer.png').convert()
diamond_pick_img = pygame.image.load('diamond_pick.png').convert()
diamond_axe_img = pygame.image.load('diamond_axe.png').convert()
diamond_shovel_img = pygame.image.load('diamond_shovel.png').convert()
diamond_sword_img = pygame.image.load('diamond_sword.png').convert()
diamond_hammer_img = pygame.image.load('diamond_hammer.png').convert()
hand_img = pygame.image.load('hand.png').convert()
filler_img = pygame.image.load('filler.png').convert()

stone_particle_img = pygame.image.load('stone_particle.png').convert()
coal_particle_img = pygame.image.load('coal_particle.png').convert()
iron_particle_img = pygame.image.load('iron_particle.png').convert()
diamond_particle_img = pygame.image.load('diamond_particle.png').convert()
blood_particle_img = pygame.image.load('blood_particle.png').convert()
cave_wall_cracking_1_img = pygame.image.load('cave_wall_cracking_1.png').convert()
cave_wall_cracking_2_img = pygame.image.load('cave_wall_cracking_2.png').convert()
cave_wall_cracking_3_img = pygame.image.load('cave_wall_cracking_3.png').convert()
cave_wall_cracking_4_img = pygame.image.load('cave_wall_cracking_4.png').convert()

sheep_img = pygame.image.load('sheep.png').convert()

cave_wall_cracking_1_img.set_colorkey((255,255,255))
cave_wall_cracking_2_img.set_colorkey((255,255,255))
cave_wall_cracking_3_img.set_colorkey((255,255,255))
cave_wall_cracking_4_img.set_colorkey((255,255,255))
forest_img.set_colorkey((255,255,255))
furnace_back_img.set_colorkey((255,255,255))
full_heart_img.set_colorkey((255,255,255))
half_heart_img.set_colorkey((255,255,255))
empty_heart_img.set_colorkey((255,255,255))
full_hunger_img.set_colorkey((255,255,255))
half_hunger_img.set_colorkey((255,255,255))
empty_hunger_img.set_colorkey((255,255,255))

hot_bar_select_img.set_colorkey((255,255,255))
furnace_img.set_colorkey((255,255,255))
stone_img.set_colorkey((255,255,255))
stick_img.set_colorkey((0,101,0))
wood_img.set_colorkey((255,255,255))
planks_img.set_colorkey((255,255,255))
furnace_img.set_colorkey((255,255,255))
grass_img.set_colorkey((255,255,255))
dirt_img.set_colorkey((255,255,255))
sheeps_blood_img.set_colorkey((255,255,255))
sheep_meat_img.set_colorkey((255,255,255))
sheep_meat_cooked_img.set_colorkey((255,255,255))
iron_ore_img.set_colorkey((255,255,255))
iron_pieces_img.set_colorkey((242,242,242))
iron_ingot_img.set_colorkey((255,255,255))
coal_img.set_colorkey((35,35,35))
diamond_img.set_colorkey((255,255,255))

wood_pick_img.set_colorkey((0,44,0))
wood_axe_img.set_colorkey((0,44,0))
wood_shovel_img.set_colorkey((0,44,0))
wood_sword_img.set_colorkey((0,44,0))
wood_hammer_img.set_colorkey((0,44,0))
stone_pick_img.set_colorkey((63,64,63))
stone_axe_img.set_colorkey((63,64,63))
stone_shovel_img.set_colorkey((63,64,63))
stone_sword_img.set_colorkey((63,64,63))
stone_hammer_img.set_colorkey((63,64,63))
iron_pick_img.set_colorkey((64,129,128))
iron_axe_img.set_colorkey((64,129,128))
iron_shovel_img.set_colorkey((64,129,128))
iron_sword_img.set_colorkey((64,129,128))
iron_hammer_img.set_colorkey((64,129,128))
diamond_pick_img.set_colorkey((66,67,255))
diamond_axe_img.set_colorkey((66,67,255))
diamond_shovel_img.set_colorkey((66,67,255))
diamond_sword_img.set_colorkey((66,67,255))
diamond_hammer_img.set_colorkey((66,67,255))

hand_img.set_colorkey((239,229,176))
sheep_img.set_colorkey((255,255,255))
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

class item_addition_txt:
    def __init__(self,txt,x,y):
        self.txt = txt
        self.y = y
        self.x = x
        self.h = 0
    def draw(self,item_addition_text):
        for a in item_addition_text:
            if a != self and a.x>self.x-200 and a.x<self.x+200 and a.y>self.y-20 and a.y<self.y+20:
                self.y-=50
        write(self.x,self.y-self.h,self.txt,(0,0,0),25)
        self.h+=1
        if self.h>100:
            return True
        else:
            return False

class particle:
    def __init__(self,x,y,t):
        self.x = x
        self.y = y
        self.h = y
        self.xc = random.randint(-15,15)
        self.yc = random.randint(-10,10)
        self.rotation = random.randint(-10,10)
        self.rotated = random.randint(0,90)
        if t == 'wood': self.img = wood_particle_img
        elif t == 'stone': self.img = stone_particle_img
        elif t == 'coal': self.img = coal_particle_img
        elif t == 'iron': self.img = iron_particle_img
        elif t == 'diamond': self.img = diamond_particle_img
        elif t == 'blood': self.img = blood_particle_img
    def moaw(self,scroll):
        self.img2 = pygame.transform.rotate(self.img,self.rotated)
        self.rotated+=self.rotation
        self.x+=round(self.xc)
        self.y+=round(self.yc)
        self.yc+=0.4
        self.xc*=0.9
        screen.blit(self.img2,(self.x-scroll,self.y))
        if self.y-self.h>100:
            return True
        else:
            return False

class animal:
    def __init__(self,typ,loc):
        self.typ = typ
        self.loc = loc
        self.x = -425
        self.target = random.randint(100,1000)
        self.direction = 'R'
        self.moving = 'True'
        self.health = 20
        self.y = 450
        self.yc = 0
        self.xc = 0
        self.image = sheep_img
    def move(self):
        if not self.moving and random.randint(1,100-((20-self.health)*4)) == 1:
            if self.direction == 'R':
                self.direction = 'l'
            else:
                self.direction = 'R'
        if not self.moving and random.randint(1,100-((20-self.health)*4)) == 1:
            self.target = random.randint(-500-((20-self.health)*50),1600)
            self.moving = True
        if self.moving and self.y > 450:
            if self.target>self.x:
                self.direction = 'R'
                self.x+=2+(20-self.health)
                if self.target<self.x:
                    self.moving = False
            else:
                self.direction = 'L'
                self.x-=2+(20-self.health)
                if self.target>self.x:
                    self.moving = False
                if self.x<-400:
                    return True
        self.x+=self.xc
        if self.xc>0:
            self.xc-=1
        elif self.xc<0:
            self.xc+=1
        if self.y<460:
            self.y+=self.yc
            self.yc+=1
        return False
    
    def draw(self,scroll):
        img2 = self.image
        if self.direction == 'R':
            img2 = pygame.transform.flip(img2,True,False)
        screen.blit(img2,(self.x-scroll,self.y))

    def hitted(self,screennum,mpos,scroll,tool,particles,inv_list,item_addition_text):
        if screennum == self.loc and mpos[0]+scroll>self.x and mpos[0]+scroll<self.x+430 and mpos[1]>self.y and mpos[1]<self.y+256:
            self.yc = -20
            self.y = 449
            self.xc = round((mpos[0]+scroll-self.x-215)/7)*-1
            damage = 1
            if 'sword' in tool:
                damage+=2
            if 'stone' in tool:
                damage+=1
            elif 'iron' in tool:
                damage+=2
            elif 'diamond' in tool:
                damage+=4
            self.health-=damage
            for a in range(damage*3):
                particles.append(particle(mpos[0]+scroll+random.randint(-10,10),mpos[1]+random.randint(-10,10),'blood'))
            if self.health<1:
                inv_list,item_addition_text = inv_add('sheeps_blood',random.randint(0,3),inv_list,item_addition_text,mpos)
                inv_list,item_addition_text = inv_add('sheep_meat',random.randint(0,1),inv_list,item_addition_text,mpos)
        return particles,inv_list,item_addition_text
    
class item:
    def __init__(self,typ,inv_list):
        self.typ = typ
        self.max_stack = 16
        self.image = 0
        self.max_dur = 6000
        if self.typ == 'grass': self.image = grass_img
        elif self.typ == 'dirt': self.image = dirt_img
        elif self.typ == 'stone': self.image = stone_img
        elif self.typ == 'wood': self.image = wood_img
        elif self.typ == 'plank': self.image = planks_img
        elif self.typ == 'furnace': self.image = furnace_img
        elif self.typ == 'stick': self.image = stick_img
        elif self.typ == 'sheeps_blood': self.image = sheeps_blood_img
        elif self.typ == 'sheep_meat': self.image = sheep_meat_img
        elif self.typ == 'sheep_meat_cooked': self.image = sheep_meat_cooked_img
        elif self.typ == 'coal_ore': self.image = coal_ore_img
        elif self.typ == 'iron_ore': self.image = iron_ore_img
        elif self.typ == 'diamond_ore': self.image = diamond_ore_img
        elif self.typ == 'iron_pieces': self.image = iron_pieces_img
        elif self.typ == 'iron_ingot': self.image = iron_ingot_img
        elif self.typ == 'coal': self.image = coal_img
        elif self.typ == 'diamond': self.image = diamond_img
        else: self.max_stack = 1
        if self.typ == 'wood_pick': self.image,self.max_dur = wood_pick_img,50
        elif self.typ == 'wood_axe': self.image,self.max_dur = wood_axe_img,50
        elif self.typ == 'wood_shovel': self.image,self.max_dur = wood_shovel_img,50
        elif self.typ == 'wood_sword': self.image,self.max_dur = wood_sword_img,50
        elif self.typ == 'wood_hammer': self.image,self.max_dur = wood_hammer_img,5
        elif self.typ == 'stone_pick': self.image,self.max_dur = stone_pick_img,100
        elif self.typ == 'stone_axe': self.image,self.max_dur = stone_axe_img,100
        elif self.typ == 'stone_shovel': self.image,self.max_dur = stone_shovel_img,100
        elif self.typ == 'stone_sword': self.image,self.max_dur = stone_sword_img,100
        elif self.typ == 'stone_hammer': self.image,self.max_dur = stone_hammer_img,10
        elif self.typ == 'iron_pick': self.image,self.max_dur = iron_pick_img,200
        elif self.typ == 'iron_axe': self.image,self.max_dur = iron_axe_img,200
        elif self.typ == 'iron_shovel': self.image,self.max_dur = iron_shovel_img,200
        elif self.typ == 'iron_sword': self.image,self.max_dur = iron_sword_img,200
        elif self.typ == 'iron_hammer': self.image,self.max_dur = iron_hammer_img,20
        elif self.typ == 'diamond_pick': self.image,self.max_dur = diamond_pick_img,500
        elif self.typ == 'diamond_axe': self.image,self.max_dur = diamond_axe_img,500
        elif self.typ == 'diamond_shovel': self.image,self.max_dur = diamond_shovel_img,500
        elif self.typ == 'diamond_sword': self.image,self.max_dur = diamond_sword_img,500
        elif self.typ == 'diamond_hammer': self.image,self.max_dur = diamond_hammer_img,50
        self.dur = self.max_dur
        
        if self.image == 0: self.image = filler_img
        self.stop = False
        for b in range(5):
            for a in range(10):
                if not self.stop:
                    if inv_list[a][b] == []:
                        self.inv_loc = [a,b]
                        self.stop = True
                    else:
                        if inv_list[a][b][0].typ == self.typ and len(inv_list[a][b])<self.max_stack:
                            self.inv_loc = [a,b]
                            self.stop = True
    def inv_draw(self,stack,height):
        screen.blit(self.image,(self.inv_loc[0]*80+113,self.inv_loc[1]*80+213+height))
        if stack != 1:
            write(self.inv_loc[0]*80+113,self.inv_loc[1]*80+213+height,str(stack),(255,255,255),15)
        if self.dur!=6000:
            pygame.draw.rect(screen,(100,100,100),pygame.Rect(self.inv_loc[0]*80+113,self.inv_loc[1]*80+260+height,48,15))
            pygame.draw.rect(screen,(180,180,180),pygame.Rect(self.inv_loc[0]*80+114,self.inv_loc[1]*80+261+height,round(self.dur/self.max_dur*48),13))
    def inv_hand_draw(self,x,y,stack):
        screen.blit(self.image,(x-40,y-40))
        if stack != 1:
            write(x-40,y-40,str(stack),(255,255,255),15)
        if self.dur!=6000:
            pygame.draw.rect(screen,(100,100,100),pygame.Rect(x-41,y+7,50,15))
            pygame.draw.rect(screen,(180,180,180),pygame.Rect(x-40,y+8,round(self.dur/self.max_dur*48),13))

def inv_add(typ,nums,inv_list,item_addition_text,mpos):
    for a in range(nums):
        itemm = item(typ,inv_list)
        if itemm.stop == False:
            del itemm
            item_addition_text.append(item_addition_txt('Full Inventry',mpos[0],mpos[1]))
        else:
            inv_list[itemm.inv_loc[0]][itemm.inv_loc[1]].append(itemm)
    if nums!= 0:
        item_addition_text.append(item_addition_txt('+'+str(nums)+' '+typ,mpos[0],mpos[1]))
    return inv_list,item_addition_text

def inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,item_addition_text,screennum,smelted_slot,mpos,mprs,kprs,h):
    if kprs[pygame.K_DELETE]:
        inv_hand = []
    inv_x = 20
    if mpos[0]>260 and mpos[0]<500 and mpos[1]>30 and mpos[1]<270 and screennum == 'crafting':
        inv_x = round((mpos[0]-260)/80-0.5)*3+round((mpos[1]-(30))/80-0.5)
        inv_y = 5
    elif mpos[0]>260 and mpos[0]<340 and ((mpos[1]>30 and mpos[1]<110) or (mpos[1]>190 and mpos[1]<270)) and screennum == 'furnace':
        if mpos[1]<110:
            inv_x = 0
        else:
            inv_x = 1
        inv_y = 6
    elif mpos[0]>100 and mpos[0]<900 and mpos[1]>200+h and mpos[1]<600+h:
        inv_x = round((mpos[0]-100)/80-0.5)
        inv_y = round((mpos[1]-(200+h))/80-0.5)
    elif mpos[0]>660 and mpos[0]<740 and mpos[1]>110 and mpos[1]<190 and crafting_slot!=0 and (kprs[pygame.K_LSHIFT] or button_pre == False) and screennum == 'crafting' and crafting_slot != []:
        if mprs[0] or mprs[2] and not button_pre:
            button_pre = True
            if inv_hand == []:
                inv_hand = crafting_slot.copy() 
                crafting_slot.clear()
                for a in range(len(inv_list)):
                    if inv_list[a][5] != []:
                        if inv_list[a][5][0].dur!= 6000:
                            inv_list[a][5][0].dur-=1
                            if inv_list[a][5][0].dur == 0:
                                del inv_list[a][5][0]
                        else:
                            del inv_list[a][5][0]
            elif inv_hand[0].typ == crafting_slot[0].typ and len(inv_hand)<=crafting_slot[0].max_stack-len(crafting_slot):
                for a in range(len(crafting_slot)):
                    inv_hand.append(crafting_slot[0])
                    del crafting_slot[0]
                for a in range(len(inv_list)):
                    if inv_list[a][5] != []:
                        if inv_list[a][5][0].dur!= 6000:
                            inv_list[a][5][0].dur-=1
                            if inv_list[a][5][0].dur == 0:
                                del inv_list[a][5][0]
                        else:
                            del inv_list[a][5][0]
            elif kprs[pygame.K_LSHIFT]:
                for a in range(len(crafting_slot)):
                    inv_list,item_addition_text = inv_add(crafting_slot[0].typ,1,inv_list,item_addition_text,mpos)
                    del crafting_slot[0]
                for a in range(len(inv_list)):
                    if inv_list[a][5] != []:
                        if inv_list[a][5][0].dur!= 6000:
                            inv_list[a][5][0].dur-=1
                            if inv_list[a][5][0].dur == 0:
                                del inv_list[a][5][0]
                        else:
                            del inv_list[a][5][0]
    elif mpos[0]>660 and mpos[0]<740 and mpos[1]>110 and mpos[1]<190 and smelted_slot!=0 and (kprs[pygame.K_LSHIFT] or button_pre == False) and screennum == 'furnace' and smelted_slot != []:
        if mprs[0] or mprs[2] and not button_pre:
            button_pre = True
            if inv_hand == []:
                inv_hand = smelted_slot.copy() 
                smelted_slot.clear()
            elif inv_hand[0].typ == smelted_slot[0].typ and len(inv_hand)<=smelted_slot[0].max_stack-len(smelted_slot):
                for a in range(len(smelted_slot)):
                    inv_hand.append(smelted_slot[0])
                    del smelted_slot[0]
            elif kprs[pygame.K_LSHIFT]:
                for a in range(len(smelted_slot)):
                    inv_list,item_addition_text = inv_add(smelted_slot[0].typ,1,inv_list,item_addition_text,mpos)
                    del smelted_slot[0]
             
    if screennum == 'crafting':
        crafting_slot = crafting(inv_list)
        if crafting_slot!=0:
            crafting_slot[0].inv_hand_draw(713,163,len(crafting_slot))
    elif screennum == 'furnace':
        if smelted_slot!=[]:
            smelted_slot[0].inv_hand_draw(713,163,len(smelted_slot))
    if inv_x != 20:
        if mprs[0] and not button_pre:
            button_pre = True
            if inv_hand == []:
                inv_hand = inv_list[inv_x][inv_y].copy() 
                inv_list[inv_x][inv_y].clear()
            else:
                if inv_list[inv_x][inv_y]!= []:
                    if inv_hand[0].typ != inv_list[inv_x][inv_y][0].typ:
                        temp = inv_hand.copy()
                        inv_hand = inv_list[inv_x][inv_y].copy()
                        for a in temp:
                            a.inv_loc = [inv_x,inv_y]
                        inv_list[inv_x][inv_y] = temp.copy()
                    else:
                        while len(inv_list[inv_x][inv_y])<inv_list[inv_x][inv_y][0].max_stack and len(inv_hand)!=0:
                            mover = inv_hand[0]
                            del inv_hand[0]
                            mover.inv_loc = [inv_x,inv_y]
                            inv_list[inv_x][inv_y].append(mover)
                else:
                    temp = inv_hand.copy()
                    inv_hand = inv_list[inv_x][inv_y].copy()
                    for a in temp:
                        a.inv_loc = [inv_x,inv_y]
                    inv_list[inv_x][inv_y] = temp.copy()
        elif mprs[2]:
            if inv_hand == [] and inv_list[inv_x][inv_y] != [] and not button_pre:
                inv_right_pre = True
                button_pre = True
                for t in range(round(len(inv_list[inv_x][inv_y])/2)):
                    if len(inv_hand)<inv_list[inv_x][inv_y][0].max_stack:
                        inv_hand.append(inv_list[inv_x][inv_y][0])
                        del inv_list[inv_x][inv_y][0]
                    else:
                        break
            elif inv_hand != [] and not inv_right_pre: 
                if not inv_item_placing_on:
                    inv_item_placing_on = True
                    button_pre = True
                    inv_item_placing = []
                    for a in range(10):
                        inv_item_placing.append([])
                        for b in range(7):
                            if inv_list[a][b] == []:
                                inv_item_placing[a].append(0)
                            else:
                                if len(inv_list[a][b]) < inv_list[a][b][0].max_stack and inv_list[a][b][0].typ == inv_hand[0].typ:
                                    inv_item_placing[a].append(0)
                                else:
                                    inv_item_placing[a].append(2)
                else:
                    if inv_item_placing[inv_x][inv_y]!= 2 and inv_item_placing[inv_x][inv_y]!= 1:
                        inv_item_placing[inv_x][inv_y] = 1
                        inv_hand[0].inv_loc = [inv_x,inv_y]
                        inv_list[inv_x][inv_y].append(inv_hand[0])
                        del inv_hand[0]
                        if inv_hand == []:
                            inv_item_placing_on = False
                            button_pre = True
    for c in range(len(inv_list)):
        for d in range(len(inv_list[c])):
            if inv_list[c][d]!=[]:
                if d<5:
                    inv_list[c][d][0].inv_draw(len(inv_list[c][d]),h)
                elif d == 5 and screennum == 'crafting':
                    inv_list[c][d][0].inv_hand_draw(313+((c//3)*80),83+((c%3)*80),len(inv_list[c][d]))
                elif d == 6 and screennum == 'furnace':
                    inv_list[c][d][0].inv_hand_draw(313,83+c*160,len(inv_list[c][d]))
                    
    if inv_hand != []:
        inv_hand[0].inv_hand_draw(mpos[0],mpos[1],len(inv_hand))
    return inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre,item_addition_text

def damage_f(health,da):
    screen.fill((255,0,0))
    if health-da == 0:
        write(400,400,'YOU DIED',(0,0,0),100)
        pygame.display.update()
        while 1:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
    pygame.display.update()
    time.sleep(0.05)
    return health-da

def hunger_f(health,hunger):
    if health<20 and hunger>5 and random.randint(0,500) == 1:
        hunger-=1
        health+=1
    if random.randint(0,4000) == 3:
        hunger-=1
        if hunger == -1:
            hunger = 0
            health = damage_f(health,da)
    return health,hunger

def smelting(furnace_smelted,furnace_fueling,inv_list,smelted_list,smelting_item):
    if inv_list[1][6] != [] and inv_list[1][6][0].typ == 'coal' and furnace_fueling == 0:
        furnace_fueling = 80
        del inv_list[1][6][0]
    if furnace_fueling > 0 and furnace_smelted == 0 and inv_list[0][6] != []:
        t_smelted = False
        if inv_list[0][6][0].typ == 'iron_pieces':
            smelting_item = 'iron_ingot'
            t_smelted = True
        elif inv_list[0][6][0].typ == 'sheep_meat':
            smelting_item = 'sheep_meat_cooked'
            t_smelted = True
        if t_smelted:
            del inv_list[0][6][0]
            furnace_smelted+=1
    if furnace_fueling > 0 and furnace_smelted > 0:
        furnace_smelted+=1
        if furnace_smelted%24 == 0 and furnace_smelted<241:
            furnace_fueling-=1
        if furnace_smelted > 239 and len(smelted_list)<16 and ((smelted_list == [])or (smelted_list[0].typ == smelting_item)):
            furnace_smelted = 0
            smelted_slot.append(item(smelting_item,inv_list))
    return furnace_smelted,furnace_fueling,inv_list,smelted_list,smelting_item
        
    
def crafting(inv_list):
    table = []
    for v in inv_list:
        table.append(v[5])
    table2 = []
    for a in table:
        if a != []:
            table2.append(a[0].typ)
        else:
            table2.append(0)
    crafting_slot = []
    if c_planks(table2): crafting_slot = [item('plank',inv_list),item('plank',inv_list),item('plank',inv_list),item('plank',inv_list)]
    elif c_stick(table2): crafting_slot = [item('stick',inv_list),item('stick',inv_list),item('stick',inv_list),item('stick',inv_list)]
    elif c_furnace(table2): crafting_slot = [item('furnace',inv_list)]
    elif c_iron_pieces(table2): crafting_slot = [item('iron_pieces',inv_list)]
    elif c_coal(table2): crafting_slot = [item('coal',inv_list)]
    elif c_diamond(table2): crafting_slot = [item('diamond',inv_list)]
    elif c_wood_pick(table2): crafting_slot = [item('wood_pick',inv_list)]
    elif c_wood_shovel(table2): crafting_slot = [item('wood_shovel',inv_list)]
    elif c_wood_axe(table2): crafting_slot = [item('wood_axe',inv_list)]
    elif c_wood_sword(table2): crafting_slot = [item('wood_sword',inv_list)]
    elif c_wood_hammer(table2): crafting_slot = [item('wood_hammer',inv_list)]
    elif c_stone_pick(table2): crafting_slot = [item('stone_pick',inv_list)]
    elif c_stone_shovel(table2): crafting_slot = [item('stone_shovel',inv_list)]
    elif c_stone_axe(table2): crafting_slot = [item('stone_axe',inv_list)]
    elif c_stone_sword(table2): crafting_slot = [item('stone_sword',inv_list)]
    elif c_stone_hammer(table2): crafting_slot = [item('stone_hammer',inv_list)]
    elif c_iron_pick(table2): crafting_slot = [item('iron_pick',inv_list)]
    elif c_iron_shovel(table2): crafting_slot = [item('iron_shovel',inv_list)]
    elif c_iron_axe(table2): crafting_slot = [item('iron_axe',inv_list)]
    elif c_iron_sword(table2): crafting_slot = [item('iron_sword',inv_list)]
    elif c_iron_hammer(table2): crafting_slot = [item('iron_hammer',inv_list)]
    elif c_diamond_pick(table2): crafting_slot = [item('diamond_pick',inv_list)]
    elif c_diamond_shovel(table2): crafting_slot = [item('diamond_shovel',inv_list)]
    elif c_diamond_axe(table2): crafting_slot = [item('diamond_axe',inv_list)]
    elif c_diamond_sword(table2): crafting_slot = [item('diamond_sword',inv_list)]
    elif c_diamond_hammer(table2): crafting_slot = [item('diamond_hammer',inv_list)]
    
    if crafting_slot != []:
        return crafting_slot
    else:
        return 0

def c_planks(table2):
    num = 0
    for a in table2:
        if a == 'wood': num+=1
        elif a != 0: num+=2
    if num == 1: return True
    else: return False
def c_stick(table2):
    possibles = [['plank','plank',0,0,0,0,0,0,0,0],[0,'plank','plank',0,0,0,0,0,0,0],[0,0,0,'plank','plank',0,0,0,0,0],[0,0,0,0,'plank','plank',0,0,0,0],[0,0,0,0,0,0,'plank','plank',0,0],[0,0,0,0,0,0,0,'plank','plank',0]]
    if table2 in possibles:return True
    else:return False

def c_wood_pick(table2):
    if table2 == ['plank',0,0,'plank','stick','stick','plank',0,0,0]: return True
    else: return False
def c_wood_axe(table2):
    if table2 == [0,0,0,'plank','stick','stick','plank','plank',0,0]: return True
    else: return False
def c_wood_shovel(table2):
    if table2 == [0,0,0,'plank','stick','stick',0,0,0,0]: return True
    else: return False
def c_wood_sword(table2):
    if table2 == [0,0,0,'plank','plank','stick',0,0,0,0]: return True
    else: return False
def c_wood_hammer(table2):
    if table2 == ['plank','plank',0,'plank','stick','stick','plank','plank',0,0]: return True
    else: return False

def c_stone_pick(table2):
    if table2 == ['stone',0,0,'stone','stick','stick','stone',0,0,0]: return True
    else: return False
def c_stone_axe(table2):
    if table2 == [0,0,0,'stone','stick','stick','stone','stone',0,0]: return True
    else: return False
def c_stone_shovel(table2):
    if table2 == [0,0,0,'stone','stick','stick',0,0,0,0]: return True
    else: return False
def c_stone_sword(table2):
    if table2 == [0,0,0,'stone','stone','stick',0,0,0,0]: return True
    else: return False
def c_stone_hammer(table2):
    if table2 == ['stone','stone',0,'stone','stick','stick','stone','stone',0,0]: return True
    else: return False

def c_iron_pick(table2):
    if table2 == ['iron_ingot',0,0,'iron_ingot','stick','stick','iron_ingot',0,0,0]: return True
    else: return False
def c_iron_axe(table2):
    if table2 == [0,0,0,'iron_ingot','stick','stick','iron_ingot','iron_ingot',0,0]: return True
    else: return False
def c_iron_shovel(table2):
    if table2 == [0,0,0,'iron_ingot','stick','stick',0,0,0,0]: return True
    else: return False
def c_iron_sword(table2):
    if table2 == [0,0,0,'iron_ingot','iron_ingot','stick',0,0,0,0]: return True
    else: return False
def c_iron_hammer(table2):
    if table2 == ['iron_ingot','iron_ingot',0,'iron_ingot','stick','stick','iron_ingot','iron_ingot',0,0]: return True
    else: return False

def c_diamond_pick(table2):
    if table2 == ['diamond',0,0,'diamond','stick','stick','diamond',0,0,0]: return True
    else: return False
def c_diamond_axe(table2):
    if table2 == [0,0,0,'diamond','stick','stick','diamond','diamond',0,0]: return True
    else: return False
def c_diamond_shovel(table2):
    if table2 == [0,0,0,'diamond','stick','stick',0,0,0,0]: return True
    else: return False
def c_diamond_sword(table2):
    if table2 == [0,0,0,'diamond','diamond','stick',0,0,0,0]: return True
    else: return False
def c_diamond_hammer(table2):
    if table2 == ['diamond','diamond',0,'diamond','stick','stick','diamond','diamond',0,0]: return True
    else: return False

def c_furnace(table2):
    if table2 == ['stone','stone','stone','stone',0,'stone','stone','stone','stone',0]:return True
    else: return False
    
def c_iron_pieces(table2):
    if ('wood_hammer' in table2 or 'stone_hammer' in table2 or 'iron_hammer' in table2 or 'diamond_hammer' in table2) and 'iron_ore' in table2: return True 
    else: return False
def c_coal(table2):
    if ('wood_hammer' in table2 or 'stone_hammer' in table2 or 'iron_hammer' in table2 or 'diamond_hammer' in table2) and 'coal_ore' in table2: return True 
    else: return False
def c_diamond(table2):
    if ('wood_hammer' in table2 or 'stone_hammer' in table2 or 'iron_hammer' in table2 or 'diamond_hammer' in table2) and 'diamond_ore' in table2: return True 
    else: return False

screennum = 'house'
last_screennum = 'house'
button_pre = False
inv_pre = False
house_scroll = 0
map_scroll = 0
cave_scroll = 0
forest_scroll = 0
inv_hand = []
inv_item_placing_on = False
inv_item_placing = []
inv_right_pre = False
crafting_slot = 0
smelted_slot = []
hot_bar_select = 1
swing_animation = 100
eat_animation = 100
item_addition_text = []
tree_health = [5]
cave_health = [[5,5],[5,5],[5,5],[5,5],[5,5]]
furnace_in_house = False
furnace_fueling = 0
furnace_smelted = 0
smelting_item = 0
cave_particles = []
forest_particles = []
animals = []
hunger= 20
health = 20

inv_list = []
for y in range(10):
    inv_list.append([])
    for x in range(7):
        inv_list[y].append([])

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((100, 55, 20))
    mpos = pygame.mouse.get_pos()
    mprs = pygame.mouse.get_pressed()
    kprs = pygame.key.get_pressed()
    if random.randint(0,20) == 10 and len(animals)<2:
        if random.randint(0,1) == 1:
            animals.append(animal('sheep','cave'))
        else:
            animals.append(animal('sheep','forest'))
    health,hunger = hunger_f(health,hunger)
    furnace_smelted,furnace_fueling,inv_list,smelted_slot,smelting_item = smelting(furnace_smelted,furnace_fueling,inv_list,smelted_slot,smelting_item)
    if screennum == 'crafting':
        screen.blit(crafting_img,(0,0))
        inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre,item_addition_text = inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,item_addition_text,screennum,smelted_slot,mpos,mprs,kprs,100)
    
    if screennum == 'map':
        if kprs[pygame.K_a]and map_scroll>0: map_scroll-=10
        elif kprs[pygame.K_d]and map_scroll<600: map_scroll+=10
        screen.blit(main_map_img,(0-map_scroll,0))
        if mpos[0]>0-map_scroll and mpos[0]<550-map_scroll and mpos[1]>450 and mpos[1]<800 and mprs[0] and not button_pre:
            button_pre = True
            screennum = 'forest'
        if mpos[0]>0-map_scroll and mpos[0]<350-map_scroll and mpos[1]>0 and mpos[1]<350 and mprs[0] and not button_pre:
            button_pre = True
            screennum = 'cave'
    elif screennum == 'forest':
        if kprs[pygame.K_a]and forest_scroll>0: forest_scroll-=10
        elif kprs[pygame.K_d]and forest_scroll<1000: forest_scroll+=10
        screen.blit(forest_img,(0-forest_scroll,0))
        remove_particles = []
        for p in forest_particles:
            if p.moaw(forest_scroll):
                remove_particles.append(p)
        for p in remove_particles:
            forest_particles.remove(p)
        if swing_animation == 10:
            damage = 1
            if inv_list[hot_bar_select-1][4] == []:
                damage = 1
            elif 'axe' in inv_list[hot_bar_select-1][4][0].typ:
                damage+=1
            if inv_list[hot_bar_select-1][4] != [] and 'stone' in inv_list[hot_bar_select-1][4][0].typ:
                damage+=1
            elif inv_list[hot_bar_select-1][4] != [] and 'iron' in inv_list[hot_bar_select-1][4][0].typ:
                damage+=2
            elif inv_list[hot_bar_select-1][4] != [] and 'diamond' in inv_list[hot_bar_select-1][4][0].typ:
                damage+=3
            tree_health[0]-=damage
            if tree_health[0]<0:
                if inv_list[hot_bar_select-1][4] != [] and inv_list[hot_bar_select-1][4][0].dur != 6000:
                    inv_list[hot_bar_select-1][4][0].dur-=1
                    if inv_list[hot_bar_select-1][4][0].dur == 0:
                        del inv_list[hot_bar_select-1][4][0]
                tree_health[0]+=5
                inv_add('wood',1,inv_list,item_addition_text,mpos)
    elif screennum == 'cave':
        screen.blit(cave_img,(0-cave_scroll,0))
        for a in range(len(cave_health)):
            if cave_health[a][1] == 5:
                screen.blit(cave_wall_stone_img,((a*290)+330-cave_scroll,100))
            elif cave_health[a][1] == 10: screen.blit(cave_wall_coal_img,((a*290)+330-cave_scroll,100))
            elif cave_health[a][1] == 15: screen.blit(cave_wall_iron_img,((a*290)+330-cave_scroll,100))
            elif cave_health[a][1] == 20: screen.blit(cave_wall_diamond_img,((a*290)+330-cave_scroll,100))
            cave_damaged = cave_health[a][0]/cave_health[a][1]*100
            if cave_damaged<100 and cave_damaged>74:
                screen.blit(cave_wall_cracking_1_img,((a*290)+330-cave_scroll,100))
            elif cave_damaged>49 and cave_damaged<75:
                screen.blit(cave_wall_cracking_2_img,((a*290)+330-cave_scroll,100))
            elif cave_damaged>24 and cave_damaged<50:
                screen.blit(cave_wall_cracking_3_img,((a*290)+330-cave_scroll,100))
            elif  cave_damaged>-1 and cave_damaged<25:
                screen.blit(cave_wall_cracking_4_img,((a*290)+330-cave_scroll,100))
        remove_particles = []
        for p in cave_particles:
            if p.moaw(cave_scroll):
                remove_particles.append(p)
        for p in remove_particles:
            cave_particles.remove(p)
        if kprs[pygame.K_a]and cave_scroll>0: cave_scroll-=10
        elif kprs[pygame.K_d]and cave_scroll<1000: cave_scroll+=10
        cave_mouse_loc = round((mpos[0]-455+cave_scroll)/290)
        if swing_animation == 10 and cave_mouse_loc>-1 and cave_mouse_loc<5:
            damage = 0
            if inv_list[hot_bar_select-1][4] == []:
                damage = 0
            elif 'pick' in inv_list[hot_bar_select-1][4][0].typ:
                damage+=1
                if inv_list[hot_bar_select-1][4] != [] and 'wood' in inv_list[hot_bar_select-1][4][0].typ:
                    if cave_health[cave_mouse_loc][1]>5:
                        damage = 0
                elif inv_list[hot_bar_select-1][4] != [] and 'stone' in inv_list[hot_bar_select-1][4][0].typ:
                    damage+=1
                    if cave_health[cave_mouse_loc][1]>15:
                        damage = 0
                elif inv_list[hot_bar_select-1][4] != [] and 'iron' in inv_list[hot_bar_select-1][4][0].typ:
                    damage+=2
                elif inv_list[hot_bar_select-1][4] != [] and 'diamond' in inv_list[hot_bar_select-1][4][0].typ:
                    damage+=4
            cave_health[cave_mouse_loc][0]-=damage
            if cave_health[cave_mouse_loc][0]<1:
                if inv_list[hot_bar_select-1][4] != [] and inv_list[hot_bar_select-1][4][0].dur != 6000:
                    inv_list[hot_bar_select-1][4][0].dur-=1
                    if inv_list[hot_bar_select-1][4][0].dur == 0:
                        del inv_list[hot_bar_select-1][4][0]
                if cave_health[cave_mouse_loc][1] == 5:
                    inv_add('stone',1,inv_list,item_addition_text,mpos)
                    for a in range(100):
                        cave_particles.append(particle(random.randint(cave_mouse_loc*290+345,cave_mouse_loc*290+455+63),random.randint(100,480),'stone'))
                elif cave_health[cave_mouse_loc][1] == 10:
                    inv_add('coal_ore',1,inv_list,item_addition_text,mpos)
                    for a in range(100):
                        cave_particles.append(particle(random.randint(cave_mouse_loc*290+345,cave_mouse_loc*290+455+63),random.randint(100,480),'coal'))
                elif cave_health[cave_mouse_loc][1] == 15:
                    inv_add('iron_ore',1,inv_list,item_addition_text,mpos)
                    for a in range(100):
                        cave_particles.append(particle(random.randint(cave_mouse_loc*290+345,cave_mouse_loc*290+455+63),random.randint(100,480),'iron'))
                elif cave_health[cave_mouse_loc][1] == 20:
                    inv_add('diamond_ore',1,inv_list,item_addition_text,mpos)
                    for a in range(100):
                        cave_particles.append(particle(random.randint(cave_mouse_loc*290+345,cave_mouse_loc*290+455+63),random.randint(100,480),'diamond'))
                num = random.randint(0,100)
                if num<=2: cave_health[cave_mouse_loc] = [20,20]
                elif num<=15: cave_health[cave_mouse_loc] = [15,15]
                elif num<=40: cave_health[cave_mouse_loc] = [10,10]
                else: cave_health[cave_mouse_loc] = [5,5]
    elif screennum == 'furnace':
        if smelted_slot!=[]:
            smelted_slot[0].inv_hand_draw(713,163,len(smelted_slot))
        pygame.draw.rect(screen,(150,50,0),pygame.Rect(260,180,80,furnace_fueling*-1))
        pygame.draw.rect(screen,(150,50,0),pygame.Rect(380,120,furnace_smelted,70))
        screen.blit(furnace_back_img,(0,0))
        inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre,item_addition_text = inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,item_addition_text,screennum,smelted_slot,mpos,mprs,kprs,100)

    for g in animals:
        if g.loc == screennum:
            if g.loc == 'cave':
                g.draw(cave_scroll)
            elif g.loc == 'forest':
                g.draw(forest_scroll)
            if g.move():
                animals.remove(g)
            
    if screennum == 'house':
        crafted_slot = 0
        if kprs[pygame.K_a]and house_scroll>0: house_scroll-=10
        elif kprs[pygame.K_d]and house_scroll<650: house_scroll+=10
        if inv_list[hot_bar_select-1][4] != [] and inv_list[hot_bar_select-1][4][0].typ == 'furnace' and swing_animation==10:
            furnace_in_house = True
            del inv_list[hot_bar_select-1][4][0]
        if not furnace_in_house: 
            screen.blit(house_img,(0-house_scroll,0))
        else:
            screen.blit(house_with_furnace_img,(0-house_scroll,0))
            if mpos[0]>50-house_scroll and mpos[0]<400-house_scroll and mpos[1]>380 and mpos[1]<640:
                if mprs[0] and not button_pre:
                    screennum = 'furnace'
                    button_pre = True
        if mpos[0]>20 and mpos[0]<120 and mpos[1]>20 and mpos[1]<80:
            screen.blit(map2_img,(20,20))
            if mprs[0] and not button_pre:
                screennum = 'map'
                button_pre = True
        else:
            screen.blit(map_img,(20,20))
        if mpos[0]>1120-house_scroll and mpos[0]<1360-house_scroll and mpos[1]>380 and mpos[1]<640:
            if mprs[0] and not button_pre:
                screennum = 'crafting'
                button_pre = True
        
    elif screennum != 'inv':
        if mpos[0]>20 and mpos[0]<150 and mpos[1]>20 and mpos[1]<80:
            screen.blit(home2_img,(20,20))
            if mprs[0] and not button_pre:
                screennum = 'house'
                button_pre = True
        else:
            screen.blit(home_img,(20,20))
    else:
        screen.blit(inventry_img,(0,0))
        inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre,item_addition_text = inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,item_addition_text,screennum,smelted_slot,mpos,mprs,kprs,0)
    if kprs[pygame.K_e] and not inv_pre:
        inv_pre = True
        if screennum == 'inv':
            screennum = last_screennum
        else:
            last_screennum = screennum
            screennum = 'inv'
    if screennum != 'inv' and screennum != 'crafting' and screennum != 'furnace':
        kill_item_addition_text = False
        for a in range(len(item_addition_text)):
            if item_addition_text[a].draw(item_addition_text):
                kill_item_addition_text = True
        if kill_item_addition_text == True:
            del item_addition_text[0]

        if mprs[0] and not button_pre and swing_animation>69:
            swing_animation = 0
            
        if inv_list[hot_bar_select-1][4] != []:
            hand_image = inv_list[hot_bar_select-1][4][0].image
        else:
            hand_image = hand_img
        eat_x = 0
        eat_y = 0
        if swing_animation<10:
            hand_image = pygame.transform.smoothscale(hand_image,(250-(swing_animation*4),250-(swing_animation*8)))
            hand_image = pygame.transform.flip(hand_image,True,False)
            hand_image = pygame.transform.rotate(hand_image,round(swing_animation*6)-15)
            swing_x = swing_animation*-4
            swing_y = swing_animation*-2
        elif swing_animation<70:
            hand_image = pygame.transform.smoothscale(hand_image,(170+swing_animation,170+swing_animation))
            hand_image = pygame.transform.flip(hand_image,True,False)
            hand_image = pygame.transform.rotate(hand_image,45-round(swing_animation))
            swing_x = -40+(swing_animation/9*4)
            swing_y = 10-round(swing_animation/9)
        else:
            hand_image = pygame.transform.smoothscale(hand_image,(250,250))
            hand_image = pygame.transform.flip(hand_image,True,False)
            hand_image = pygame.transform.rotate(hand_image,-15)
            swing_x = 0
            swing_y = 0
            swing_animation-=1
        swing_animation+=1
        if inv_list[hot_bar_select-1][4] != [] and (inv_list[hot_bar_select-1][4][0].typ == 'sheeps_blood' or inv_list[hot_bar_select-1][4][0].typ == 'sheep_meat' or inv_list[hot_bar_select-1][4][0].typ == 'sheep_meat_cooked'):
            swing_x = 0
            swing_y = 0
            if mprs[2] and not button_pre and eat_animation>69:
                eat_animation = 0
            if eat_animation<70:
                hand_image = inv_list[hot_bar_select-1][4][0].image
                if eat_animation<70:
                    hand_image = pygame.transform.smoothscale(hand_image,(250,250))
                    hand_image = pygame.transform.rotate(hand_image,20)
                    eat_x = eat_animation%20*-2
                    eat_y = eat_animation%20*-5
                else:
                    eat_x = 0
                    eat_y = 0
                    eat_animation-=1
                eat_animation+=1
                if eat_animation == 69:
                    if inv_list[hot_bar_select-1][4][0].typ == 'sheeps_blood':
                        hunger+=2
                        health = damage_f(health,1)
                    elif inv_list[hot_bar_select-1][4][0].typ == 'sheep_meat':
                        hunger+=1
                        health = damage_f(health,3)
                    elif inv_list[hot_bar_select-1][4][0].typ == 'sheep_meat_cooked':
                        hunger+=8
                    if hunger>20:
                        hunger = 20
                    del inv_list[hot_bar_select-1][4][0]
                    
        screen.blit(hand_image,(740+swing_x+eat_x,530+swing_y+eat_y))
        for a in range(0,10):
            if health-(a*2)>1:
                screen.blit(full_heart_img,(a*30+160,100))
            elif health-(a*2)>0:
                screen.blit(half_heart_img,(a*30+160,100))
            else:
                screen.blit(empty_heart_img,(a*30+160,100))
            if hunger-(a*2)>1:
                screen.blit(full_hunger_img,(a*30+480,100))
            elif hunger-(a*2)>0:
                screen.blit(half_hunger_img,(a*30+480,100))
            else:
                screen.blit(empty_hunger_img,(a*30+480,100))
                
        screen.blit(hot_bar_img,(160,10))
        if hot_bar_select != 0:
            screen.blit(hot_bar_select_img,(hot_bar_select*80+80,10))
        else:
            screen.blit(hot_bar_select_img,(880,10))
        if swing_animation == 10:
            for q in animals:
                if inv_list[hot_bar_select-1][4] == []:
                    if screennum == 'cave':
                        cave_particles,inv_list,item_addition_text = q.hitted(screennum,mpos,cave_scroll,'hand',cave_particles,inv_list,item_addition_text)
                    elif screennum == 'forest':
                        forest_particles,inv_list,item_addition_text = q.hitted(screennum,mpos,forest_scroll,'hand',forest_particles,inv_list,item_addition_text)
                else:
                    if screennum == 'cave':
                        cave_particles,inv_list,item_addition_text = q.hitted(screennum,mpos,cave_scroll,inv_list[hot_bar_select-1][4][0].typ,cave_particles,inv_list,item_addition_text)
                    elif screennum == 'forest':
                        forest_particles,inv_list,item_addition_text = q.hitted(screennum,mpos,forest_scroll,inv_list[hot_bar_select-1][4][0].typ,forest_particles,inv_list,item_addition_text)
                if q.health<1:
                    for w in range(150):
                        if screennum == 'cave':
                            cave_particles.append(particle(random.randint(q.x+20,q.x+410),random.randint(q.y,q.y+256),'blood'))
                        elif screennum == 'forest':
                            forest_particles.append(particle(random.randint(q.x+20,q.x+410),random.randint(q.y,q.y+256),'blood'))
                    animals.remove(q)
                    break
        for a in range(len(inv_list)):
            if inv_list[a][4] != []:
                inv_list[a][4][0].inv_hand_draw(a*80+213,63,len(inv_list[a][4]))
            
        
    if kprs[pygame.K_m]:
        inv_list,item_addition_text = inv_add('stone',1,inv_list,item_addition_text,mpos)

    if inv_item_placing_on:
        if not mprs[2]:
            inv_item_placing_on = False
            inv_item_placing.clear()
            
    if kprs[pygame.K_0]: hot_bar_select = 0
    elif kprs[pygame.K_1]: hot_bar_select = 1
    elif kprs[pygame.K_2]: hot_bar_select = 2
    elif kprs[pygame.K_3]: hot_bar_select = 3
    elif kprs[pygame.K_4]: hot_bar_select = 4
    elif kprs[pygame.K_5]: hot_bar_select = 5
    elif kprs[pygame.K_6]: hot_bar_select = 6
    elif kprs[pygame.K_7]: hot_bar_select = 7
    elif kprs[pygame.K_8]: hot_bar_select = 8
    elif kprs[pygame.K_9]: hot_bar_select = 9
    
    if inv_pre:
        if not kprs[pygame.K_e]:
            inv_pre = False
    if inv_right_pre:
        if not mprs[2]:
            inv_right_pre = False
    if button_pre:
        if not mprs[0] and not mprs[2]:
            button_pre = False
    pygame.display.flip()
    clock.tick(60)
    #print(clock.get_fps())
pygame.quit()

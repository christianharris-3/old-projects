import pygame,math,time,random
pygame.init()
screen = pygame.display.set_mode((1000, 800))
done = False
map_img = pygame.image.load('map.png').convert()
home_img = pygame.image.load('home.png').convert()
map2_img = pygame.image.load('map2.png').convert()
home2_img = pygame.image.load('home2.png').convert()
house_img = pygame.image.load('house.png').convert()
inventry_img = pygame.image.load('inventry.png').convert()
crafting_img = pygame.image.load('crafting.png').convert()
stone_img = pygame.image.load('stone.png').convert()
dirt_img = pygame.image.load('dirt.png').convert()
grass_img = pygame.image.load('grass.png').convert()
wood_img = pygame.image.load('wood.png').convert()
planks_img = pygame.image.load('planks.png').convert()
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)

    
    
class item:
    def __init__(self,typ,inv_list):
        self.typ = typ
        if self.typ == 'grass': self.image = grass_img
        elif self.typ == 'dirt': self.image = dirt_img
        elif self.typ == 'stone': self.image = stone_img
        elif self.typ == 'wood': self.image = wood_img
        elif self.typ == 'plank': self.image = planks_img
        stop = False
        for b in range(5):
            for a in range(10):
                if not stop:
                    if inv_list[a][b] == []:
                        self.inv_loc = [a,b]
                        stop = True
                    else:
                        if inv_list[a][b][0].typ == self.typ and len(inv_list[a][b])<16:
                            self.inv_loc = [a,b]
                            stop = True
    def inv_draw(self,stack,height):
        screen.blit(self.image,(self.inv_loc[0]*80+113,self.inv_loc[1]*80+213+height))
        if stack != 1:
            write(self.inv_loc[0]*80+113,self.inv_loc[1]*80+213+height,str(stack),(255,255,255),15)
    def inv_hand_draw(self,x,y,stack):
        screen.blit(self.image,(x-40,y-40))
        if stack != 1:
            write(x-40,y-40,str(stack),(255,255,255),15)

def inv_add(typ,inv_list):
    itemm = item(typ,inv_list)
    inv_list[itemm.inv_loc[0]][itemm.inv_loc[1]].append(itemm)
    return inv_list

def inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,mpos,mprs,kprs,h):
    inv_x = 20
    if mpos[0]>260 and mpos[0]<500 and mpos[1]>30 and mpos[1]<270 and h!=0:
        inv_x = round((mpos[0]-260)/80-0.5)*3+round((mpos[1]-(30))/80-0.5)
        inv_y = 5
    elif mpos[0]>100 and mpos[0]<900 and mpos[1]>200+h and mpos[1]<600+h:
        inv_x = round((mpos[0]-100)/80-0.5)
        inv_y = round((mpos[1]-(200+h))/80-0.5)
    elif mpos[0]>660 and mpos[0]<740 and mpos[1]>110 and mpos[1]<190 and crafting_slot!=0:
        if mprs[0]  or mprs[2] and not button_pre:
            button_pre = True
            if inv_hand == []:
                inv_hand = crafting_slot.copy() 
                crafting_slot.clear()
            elif inv_hand[0].typ == crafting_slot[0].typ and len(inv_hand)<13:
                while len(crafting_slot)>0:
                    inv_hand.append(crafting_slot[0])
                    del crafting_slot[0]
                    
                
            
    if h!= 0:
        crafting_slot = crafting(inv_list)
        if crafting_slot!=0:
            crafting_slot[0].inv_hand_draw(713,163,len(crafting_slot))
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
                        while len(inv_list[inv_x][inv_y])<16 and len(inv_hand)!=0:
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
                    if len(inv_hand)<16:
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
                        for b in range(6):
                            if len(inv_list[a][b]) < 16:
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
                if d!= 5:
                    inv_list[c][d][0].inv_draw(len(inv_list[c][d]),h)
                else:
                    inv_list[c][d][0].inv_hand_draw(313+((c//3)*80),83+((c%3)*80),len(inv_list[c][d]))
                    
    if inv_hand != []:
        inv_hand[0].inv_hand_draw(mpos[0],mpos[1],len(inv_hand))
    return inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre

def crafting(inv_list):
    table = []
    for v in inv_list:
        table.append(v[5])
    crafting_slot = []
    if c_planks(table): crafting_slot = [item('plank',inv_list),item('plank',inv_list),item('plank',inv_list),item('plank',inv_list)]

    if crafting_slot != []:
        return crafting_slot
    else:
        return 0

def c_planks(table):
    num = 0
    for a in table:
        if a!=[]:
            if a[0].typ == 'wood':
                num+=1
            else:
                num+=2
    if num == 1:
        return True
    else:
        return False



screennum = 'house'
last_screennum = 'house'
button_pre = False
inv_pre = False
house_scroll = 0
inv_hand = []
inv_item_placing_on = False
inv_item_placing = []
inv_right_pre = False
crafting_slot = 0

inv_list = []
for y in range(10):
    inv_list.append([])
    for x in range(6):
        inv_list[y].append([])

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0, 0, 0))
    mpos = pygame.mouse.get_pos()
    mprs = pygame.mouse.get_pressed()
    kprs = pygame.key.get_pressed()
    if screennum == 'crafting':
        screen.blit(crafting_img,(0,0))
        inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre = inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,mpos,mprs,kprs,100)
    if screennum == 'house':
        crafted_slot = 0
        if kprs[pygame.K_LEFT]and house_scroll>0: house_scroll-=10
        elif kprs[pygame.K_RIGHT]and house_scroll<650: house_scroll+=10
        screen.blit(house_img,(0-house_scroll,0))
        if mpos[0]>50 and mpos[0]<150 and mpos[1]>20 and mpos[1]<80:
            screen.blit(map2_img,(50,20))
            if mprs[0] and not button_pre:
                screennum = 'map'
                button_pre = True
        else:
            screen.blit(map_img,(50,20))
        if mpos[0]>870-house_scroll and mpos[0]<1110-house_scroll and mpos[1]>380 and mpos[1]<640:
            if mprs[0] and not button_pre:
                screennum = 'crafting'
                button_pre = True
        
    elif screennum != 'inv':
        if mpos[0]>50 and mpos[0]<150 and mpos[1]>20 and mpos[1]<80:
            screen.blit(home2_img,(50,20))
            if mprs[0] and not button_pre:
                screennum = 'house'
                button_pre = True
        else:
            screen.blit(home_img,(50,20))
    else:
        screen.blit(inventry_img,(0,0))
        inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,crafting_slot,inv_pre = inv(inv_hand,inv_list,inv_item_placing_on,inv_item_placing,inv_right_pre,button_pre,inv_pre,crafting_slot,mpos,mprs,kprs,0)
    if kprs[pygame.K_e] and not inv_pre:
        inv_pre = True
        if screennum == 'inv':
            screennum = last_screennum
        else:
            last_screennum = screennum
            screennum = 'inv'
        
    if kprs[pygame.K_m]:
        inv_list = inv_add('dirt',inv_list)
    if kprs[pygame.K_n]:
        inv_list = inv_add('grass',inv_list)
    if kprs[pygame.K_b]:
        inv_list = inv_add('stone',inv_list)
    if kprs[pygame.K_v]:
        inv_list = inv_add('wood',inv_list)
    if inv_item_placing_on:
        if not mprs[2]:
            inv_item_placing_on = False
            inv_item_placing.clear()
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
pygame.quit()
        

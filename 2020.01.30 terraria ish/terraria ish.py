import pygame,random

pygame.init()
screen = pygame.display.set_mode((1000, 650))
done = False
player_x = 30
player_y = 30
player_jumping = False
player_y_change = 0
clock = pygame.time.Clock()
stone_img = pygame.image.load('stone_img.png').convert()
dirt_img = pygame.image.load('dirt_img.png').convert()
grass_img = pygame.image.load('grass_img.png').convert()
player_img = pygame.image.load('player_img.png').convert()
player_img.set_colorkey((255,255,255))
w = 75

class block(pygame.sprite.Sprite):
    def __init__(self, x, y,t):
        super().__init__()
        if t == 'G':
            self.image = grass_img
        elif t == 'D':
            self.image = dirt_img
        elif t == 'S':
            self.image = stone_img
        elif t == 'P':
            self.image = player_img
        elif t == 'checker':
            self.image = pygame.Surface([1, 1])
            self.image.fill((0,0,0))
        self.rect = self.image.get_rect()
        self.t = t
        self.x = x
        self.y = y
        self.rect.x = x
        self.rect.y = y

    def movingx(self,px):
        self.rect.x = self.x-px
    def movingy(self,py):
        self.rect.y = py+self.y

    def check(self,block_map):
        if self.t == 'G':
            if not block_map[int(self.y/50)+9][int(self.x/50)] == ' ':
                self.image = dirt_img                   
def player_move(x,y,blocks,yh,jump,player):
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_SPACE] and not jump:
        jump = True
        yh=-15
        for k in range(len(blocks)-1):
            blocks[k].movingy(y)
    if pressed[pygame.K_d]:
        x += 5 
        for k in range(len(blocks)-1):
            blocks[k].movingx(x)
            if pygame.sprite.collide_rect(blocks[k], player):
                x-=5
                blocks[k].movingx(x)
    if pressed[pygame.K_a]:
        x -= 5
        for k in range(len(blocks)-1):
            blocks[k].movingx(x)
            if pygame.sprite.collide_rect(blocks[k], player):
                x+=5
                blocks[k].movingx(x)        
    stopyvol = False        
    for k in range(len(blocks)-1):
        blocks[k].movingy(y)
        if pygame.sprite.collide_rect(blocks[k], player):
            stopyvol = True
    if stopyvol:
        yh = 0
        jump = False
    else:
        if yh<1000:
            yh+=1
        y-=yh
        for k in range(len(blocks)-1):
            blocks[k].movingy(y)
            if pygame.sprite.collide_rect(blocks[k], player):
                y+=yh
                yh = 0
                jump = False
            blocks[k].movingy(y)
    for k in range(len(blocks)-1):
        blocks[k].movingy(y)
        blocks[k].movingx(x)
    return x,y,blocks,yh,jump

def block_place(blocks,sprite_list,x,y,player,block_map):
    mx = pygame.mouse.get_pos()
    pre = pygame.mouse.get_pressed()
    if pre[2]:
        if mx[0]>350 and mx[0]<700 and mx[1]>150 and mx[1]<500:
            blocks.append(block(int(round((mx[0]+x-25)/50))*50,int(round((mx[1]-y-25)/50))*50,'S'))
            sprite_list.add(blocks[len(blocks)-1])
            blocks[len(blocks)-1].movingx(x)
            blocks[len(blocks)-1].movingy(y)
            no_block = False
            if pygame.sprite.collide_rect(player, blocks[len(blocks)-1]):
                sprite_list.remove(blocks[len(blocks)-1])
                blocks.remove(blocks[len(blocks)-1])
                no_block = True
            else:
                for k in range(len(blocks)-2):
                    if pygame.sprite.collide_rect(blocks[k], blocks[len(blocks)-1]):
                        sprite_list.remove(blocks[len(blocks)-1])
                        blocks.remove(blocks[len(blocks)-1])
                        no_block = True
                        break
            if not no_block:
                try:
                    block_map[round(blocks[len(blocks)-1].y/50)][round(blocks[len(blocks)-1].x/50)] = 'S'
                except:
                    pass
    return blocks,sprite_list,block_map              

def block_mine(sprite_list,blocks,px,py,block_map):
    mx = pygame.mouse.get_pos()
    pre = pygame.mouse.get_pressed()
    if pre[0]:
        block_check = block(mx[0],mx[1],'checker')
        for k in blocks:
            if pygame.sprite.collide_rect(block_check,k):
                blocks.remove(k)
                sprite_list.remove(k)
                block_map[round(k.x/50)][round(k.y/50)] = ' '
                break
        block_check = 0
    return sprite_list,blocks,block_map


def world_gen(w):
    block_map = []
    for y in range(100):
        block_map.append([])
        for x in range(w):
            block_map[y].append(' ')
    sprite_list = pygame.sprite.Group()
    blocks = []
    x =  0
    y = 10
    ranchanger = 0
    while x<w:
        tempy = y
        blocks.append(block(x*50,tempy*50,'G'))
        sprite_list.add(blocks[len(blocks)-1])
        block_map[y+10][x] = 'G'
        tempy+=1
        tempy2 = tempy
        tempy3 = tempy 
        while tempy<20:
            if tempy2<tempy3+random.randint(2,4):
                blocks.append(block(x*50,tempy*50,'D'))
                sprite_list.add(blocks[len(blocks)-1])
                block_map[tempy+10][x] = 'D'
            else:
                blocks.append(block(x*50,tempy*50,'S'))
                sprite_list.add(blocks[len(blocks)-1])
                block_map[tempy+10][x] = 'S'
            tempy+=1
            tempy2+=1
        ran = random.randint(0,60)
        ranchanger+=random.randint(-1,1)
        if ran>30:
            x+=1
        elif ran>15 and ran<30:
            y+=1
        elif ran>0:
            y-=1
##    for i in block_map:
##        for y in i:
##            print(y, end = '')
##        print('')
    return sprite_list,blocks,block_map
        
sprite_list,blocks,block_map = (world_gen(w))
sprite_draw_list = pygame.sprite.Group()
player_sprite = pygame.sprite.Group()
player = block(500,300,'P')
player_sprite.add(player)
sprite_list.add(player)

for f in blocks:
    f.check(block_map)
    
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True 
    screen.fill((0, 0, 150))
    player_x,player_y,blocks,player_y_change,player_jumping = (player_move(player_x,player_y,blocks,player_y_change,player_jumping,player)) 
    blocks,sprite_list,block_map = block_place(blocks,sprite_list,player_x,player_y,player,block_map)
    sprite_list,blocks,block_map = block_mine(sprite_list,blocks,-player_x,player_y,block_map)
    sprite_list.draw(screen)
    player_sprite.draw(screen)
    pygame.display.flip()
    clock.tick(60)

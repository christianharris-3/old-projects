import pygame,math,random
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("franklingothicheavy", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class Player:
    def __init__(self):
        self.x = 400
        self.y = 100
        self.weight = 1
        self.gravity = 0
        self.slide = 0
        self.width = 10
        self.height = 10
        self.up_press = False
        self.g_press = False
        self.c_press = False
        self.creative = False
        self.win = False
    def move(self,blocks,x,y):
        prs = pygame.key.get_pressed()
        if not self.creative:
            self.fall(blocks,x,y,prs)
        else:
            self.fly(prs)
        if prs[pygame.K_c] and not self.c_press:
            self.c_press = True
            if self.creative == True:
                self.creative = False
            else:
                self.creative = True
        elif not prs[pygame.K_c]:
            self.c_press = False
    def fly(self,prs):
        if prs[pygame.K_a]: self.x-=20
        if prs[pygame.K_d]: self.x+=20
        if prs[pygame.K_w]: self.y-=20
        if prs[pygame.K_s]: self.y+=20
    def fall(self,blocks,x,y,prs):
        if prs[pygame.K_a] and self.slide<7: self.slide+=1
        if prs[pygame.K_d] and self.slide>-7: self.slide-=1
        if self.slide<0.5 and self.slide>=-0.5: self.slide = 0
        if self.slide>0 or self.slide<0:self.slide*=0.9
        if self.slide!=0:
            self.x-=self.slide
            temp,touched = self.collidex(blocks,x,y)
            if touched == 1:
                self.kill(x,y)
                return 0
            elif touched == 2:
                self.win = True
            if temp != 0:
                self.x+=temp
                self.slide = 0
        if prs[pygame.K_SPACE] and not self.up_press:
            if self.weight>0:
                self.gravity = 20
            else:
                self.gravity = -20
            self.up_press = True
        if prs[pygame.K_e] and not self.g_press:
            self.g_press = True
        elif not prs[pygame.K_e]:
            self.g_press = False
        if (self.gravity>-20 and self.weight>0) or (self.gravity<20 and self.weight<0):
            self.gravity-=self.weight
        if self.gravity!=0:
            self.y-=self.gravity
            temp,touched = self.collidey(blocks,y,x)
            if touched == 1:
                self.kill(x,y)
                return 0
            elif touched == 2:
                self.win = True
            if temp != 0:
                self.y+=temp
                if self.gravity<0:
                    self.up_press = False
                else:
                    self.up_press = True
                self.gravity = 0
            else:
                self.up_press = True
    def collidex(self,blocks,x,y):
        movement = 0
        typ = 0
        for a in range(len(blocks)):
            if self.x+self.width+x>blocks[a][0] and self.x+x<blocks[a][0]+blocks[a][2] and self.y+self.height+y>blocks[a][1] and self.y+y<blocks[a][1]+blocks[a][3]:
                if self.slide<0:
                    if movement>blocks[a][0]-(self.x+self.width+x)-0.01:
                        movement = blocks[a][0]-(self.x+self.width+x)-0.01
                        typ = blocks[a][4]
                else:
                    if movement<(blocks[a][0]+blocks[a][2])-(self.x+x)+0.01:
                        movement = (blocks[a][0]+blocks[a][2])-(self.x+x)+0.01
                        typ = blocks[a][4]
        return movement,typ
    def collidey(self,blocks,y,x):
        movement = 0
        typ = 0
        for a in range(len(blocks)):
            if self.y+self.height+y>blocks[a][1] and self.y+y<blocks[a][1]+blocks[a][3] and self.x+self.width+x>blocks[a][0] and self.x+x<blocks[a][0]+blocks[a][2]:
                if self.gravity<0:
                    if movement>blocks[a][1]-(self.y+self.height+y)-0.01:
                        movement = blocks[a][1]-(self.y+self.height+y)-0.01
                        typ = blocks[a][4]
                else:
                    if movement<(blocks[a][1]+blocks[a][3])-(self.y+y)+0.01:
                        movement = (blocks[a][1]+blocks[a][3])-(self.y+y)+0.01
                        typ = blocks[a][4]
        return movement,typ
    def draw(self,x,y):
        pygame.draw.rect(screen,(0,255,0),pygame.Rect(self.x,self.y,self.width,self.height))
    def kill(self,x,y):
        self.gravity = 0
        self.slide = 0
        self.x = 400-x
        self.y = 100-y

class particle:
    def __init__(self,x,y,sx,sy):
        self.x = x
        self.y = y
        self.sx = sx
        self.sy = sy
        self.xc = random.randint(-10,10)
        self.yc = random.randint(-15,5)
        self.col = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
    def moaw(self,x,y):
        self.x+=self.xc
        self.y+=self.yc
        self.yc+=1
        if self.xc>0:
            self.xc-=1
        elif self.xc<0:
            self.xc+=1
        pygame.draw.rect(screen,self.col,pygame.Rect(self.x+(self.sx-x),self.y+(self.sy-y),8,8))
        if self.y<800:
            return False
        else:
            return True
        
class Main:
    def __init__(self):
       self.save_blocks = []
    def run(self,blocks):
        self.screen_movex = 0
        self.screen_movey = 0
        self.screen_slidex = 0
        self.screen_slidey = 0
        self.blocks = [[-450,400,5000,50,0]]
        self.blocks = blocks
        self.particles = []
        self.del_pres = False
        self.done = False
        self.won = False
        self.player = Player()
        self.cols = [(255,255,255),(255,0,0),(0,200,0)]
        while not self.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.done = True                
            screen.fill((0,0,0))
            self.draw()
            self.screen_slide()
            self.create()
            self.win_detection()
            pygame.display.flip()
            clock.tick(60)
        self.save_blocks.append(blocks)
    def draw(self):
        if self.player.win:
            self.particles.append(particle(self.player.x,self.player.y,self.screen_movex,self.screen_movey))
        for a in range(len(self.blocks)):
            pygame.draw.rect(screen,self.cols[self.blocks[a][4]],pygame.Rect(self.blocks[a][0]-self.screen_movex,self.blocks[a][1]-self.screen_movey,self.blocks[a][2],self.blocks[a][3]))
        self.player.draw(self.screen_movex,self.screen_movey)
        self.player.move(self.blocks,self.screen_movex,self.screen_movey)
        kill = False
        for a in self.particles:
            if a.moaw(self.screen_movex,self.screen_movey):
                kill = True
        if kill: del self.particles[0]
    def create(self):
        if self.player.creative:
            if pygame.key.get_pressed()[pygame.K_q] and not self.del_pres and len(self.blocks)>0:
                del self.blocks[len(self.blocks)-1]
                self.del_pres = True
            elif not pygame.key.get_pressed()[pygame.K_q]:
                self.del_pres = False
            if pygame.mouse.get_pressed()[0] or pygame.mouse.get_pressed()[1] or pygame.mouse.get_pressed()[2]:
                if pygame.mouse.get_pressed()[2]:
                    typ = 1
                elif pygame.mouse.get_pressed()[1]:
                    typ = 2
                else:
                    typ = 0
                start_pos = pygame.mouse.get_pos()
                new = [start_pos[0]+self.screen_movex,start_pos[1]+self.screen_movey,0,0]
                while pygame.mouse.get_pressed()[0] or pygame.mouse.get_pressed()[1] or pygame.mouse.get_pressed()[2]:
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            self.done = True
                    screen.fill((0,0,0))
                    self.draw()
                    pos = pygame.mouse.get_pos()
                    new = [round(start_pos[0]+self.screen_movex),round(start_pos[1]+self.screen_movey),pos[0]-start_pos[0],pos[1]-start_pos[1],typ]
                    if new[2]<0:
                        new[2] = abs(new[2])
                        new[0] -=new[2]
                    if new[3]<0:
                        new[3] = abs(new[3])
                        new[1] -=new[3]
                    pygame.draw.rect(screen,self.cols[new[4]],pygame.Rect(new[0]-self.screen_movex,new[1]-self.screen_movey,new[2],new[3]))
                    pygame.display.update()
                    clock.tick(60)
                self.blocks.append(new)
    def screen_slide(self):
        if self.screen_slidex>1:self.screen_slidex*=0.9
        elif self.screen_slidex<-1:self.screen_slidex*=0.9
        else: self.screen_slidex = 0
        if self.screen_slidey>1:self.screen_slidey*=0.9
        elif self.screen_slidey<-1:self.screen_slidey*=0.9
        else: self.screen_slidey = 0
        self.screen_movex+=self.screen_slidex
        self.screen_movey+=self.screen_slidey
        self.player.x-=self.screen_slidex
        self.player.y-=self.screen_slidey
        move_area = 50
        if self.player.x>(400+move_area): self.screen_slidex+=(abs(self.player.x-(400+move_area))/5)
        elif self.player.x<(400-move_area): self.screen_slidex-=(abs(self.player.x-(400-move_area))/5)
        if self.player.y>(400+move_area): self.screen_slidey+=(abs(self.player.y-(400+move_area))/5)
        elif self.player.y<(400-move_area): self.screen_slidey-=(abs(self.player.y-(400-move_area))/5)
    def win_detection(self):
        if self.player.win and not self.won:
            self.win_time = 300
            self.won = True
        if self.won:
            self.win_time-=1
            if self.win_time<0:
                self.done = True

def lvl_button(x,y,num,blocks):
    pos = pygame.mouse.get_pos()
    prs = pygame.mouse.get_pressed()
    if pygame.Rect(x,y,200,80).collidepoint(pos):
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(x,y,200,80))
        if prs[0]:
            main.run(blocks)
    else:
        pygame.draw.rect(screen,(205,0,0),pygame.Rect(x,y,200,80))
    pygame.draw.rect(screen,(255,255,255),pygame.Rect(x,y,200,80),5)
    write(x+100,y+40,'LVL'+str(num),(255,255,255),60,screen)
    
done = False
main = Main()
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((0,0,0))
    write(400,150,'BLOCKS',(255,255,255),100,screen)

    lvl_button(100,300,1,[[371, 151.7592865638236, 95, 28, 0], [550, 153.7592865638236, 114, 21, 0], [725.8332301408457, 157.7592865638236, 118, 8, 0], [899.5573600114323, 141.7592865638236, 100, 15, 0], [1097.625689901749, 76.7592865638236, 95, 59, 0], [363.5756207253601, 33.60313753257947, 637, 24, 0], [462.1705576219764, 163.17846905080438, 101, 18, 1], [658.1705576219764, 165.17846905080438, 86, 19, 1], [841.8974155883325, 154.17846905080438, 83, 13, 1], [683.4813295596628, 134.17846905080438, 14, 39, 1], [847.3676824179599, 103.17846905080438, 24, 52, 1], [995.9645943651262, 150.17846905080438, 125, 21, 1], [1104.9645943651262, 129.17846905080438, 16, 42, 1], [1175.9230617643632, -9.320808961988803, 28, 92, 1], [347.6800458184759, 31.679191038011197, 40, 128, 0], [1293.9625505900558, 109.15364030757513, 98, 24, 0], [958.1332250741054, -171.84635969242487, 36, 222, 0], [986.1332250741054, -171.84635969242487, 360, 35, 0], [1344.8508506401781, -169.88276340444258, 42, 281, 0], [1168.527944671389, 130.26081031956667, 13, 537, 1], [1297.527944671389, 130.26081031956667, 26, 334, 1], [1253.527944671389, 458.78966631859726, 69, 21, 1], [1176.527944671389, 646.7896663185973, 86, 23, 1], [1313.788831458802, 468.3994099343455, 23, 375, 1], [1236.1195563144597, 815.0214505592448, 83, 22, 1], [1183.9251067855728, 800.0214505592448, 58, 23, 0], [933.6361217344122, 800.8587222281395, 56, 13, 0], [663.9015451465033, 802.3952168088917, 69, 23, 0], [1319.0615287943194, 838.5020718531263, 15, 510, 1], [707.0615287943194, 1316.5020718531264, 626, 32, 1], [344.57977940117325, 1308.5020718531264, 363, 39, 1], [343.0442011007751, 664.5020718531264, 12, 648, 1], [342.2707470606334, 487.6848029934117, 11, 177, 1], [353.2707470606334, 487.6848029934118, 488, 8, 1], [840.3215218604951, 488.6848029934118, 337, 13, 1], [1231.0961739423265, 630.8233032506107, 40, 49, 0], [1297.0961739423265, 801.8233032506107, 23, 15, 0],[1305.744347751223, 588.1650610671425, 11, 112, 0], [424.65293636029094, 798.224017820221, 86, 31, 2]])
    lvl_button(100,500,3,[[343, 117, 103, 19, 0], [411, 97, 32, 24, 0], [426, 77, 23, 23, 0], [436, 61, 28, 18, 0], [451, 34, 25, 25, 0], [442, 46, 20, 20, 0], [376, 7, 17, 17, 0], [382, 6, 0, 0, 1], [362, 9, 14, 33, 0], [345, 26, 16, 88, 0], [344, 25, 17, 92, 0], [344, 23, 21, 105, 0], [392, 8, 142, 13, 0], [474, 41, 24, 9, 1], [497, 78, 0, 1, 0], [497, 44, 27, 23, 0], [524, 34, 26, 18, 0], [465, 56, 44, 28, 0], [460, 57, 21, 31, 0], [441, 69, 109, 65, 0], [516, 55, 33, 4, 0], [506, 49, 45, 26, 0], [12, 188, 782, 8, 1], [550, -130, 14, 150, 0], [780, -249, 15, 441, 1], [540, -103, 2, 19, 1], [260, 440, 0, 0, 0], [519, -28, 13, 37, 0], [518, -24, 16, 36, 0], [521, -50, 12, 29, 0], [470, -129, 81, 10, 0], [491, -120, 0, 1, 0], [500, -120, 4, 112, 0], [470, -120, 4, 83, 0], [469, 0, 3, 8, 1], [470, -3, 3, 11, 1], [469, -4, 4, 14, 1], [477, -62, 21, 6, 1], [473, -127, 4, 10, 0], [479, -114, 15, 43, 2], [447, -99, 5, 106, 0], [449, -91, 6, 50, 1], [449, -96, 7, 7, 0], [426, -129, 44, 17, 0], [420, -130, 5, 120, 1], [375, 0, 20, 8, 2], [376, -1, 17, 2, 1], [393, -2, 2, 10, 1]])
    lvl_button(100,600,4,[[273, 563, 0, 0, 0], [238, 128, 403, 23, 0], [821, 44, 62, 11, 0], [1168, 39, 76, 15, 0], [1608, 358, 118, 20, 0], [630, 141, 607, 17, 1], [1237, 143, 290, 10, 1], [1521, 144, 19, 319, 1], [206, 528, 0, 0, 0], [1141, 42, 32, 19, 0], [1521, 461, 510, 24, 1], [2027, 461, 781, 23, 1], [2610, 355, 122, 16, 0], [1720, 359, 652, 0, 0], [2380, 355, 231, 0, 0], [2760, 167, 1, 39, 0], [2534, 6, 1, 44, 0], [2616, -7, 7, 23, 0], [2286, -63, 62, 23, 0], [1935, -38, 387, 24, 1], [2078, -190, 112, 35, 0], [2277, -333, 100, 49, 0], [1961, -396, 148, 35, 0], [1628, -482, 135, 29, 0], [1440, -481, 80, 17, 2], [1434, -487, 90, 7, 0], [185, 535, 1, 0, 0], [238, -235, 40, 378, 0], [2807, -15, 30, 497, 1], [2808, -514, 28, 500, 1]])
    lvl_button(100,400,2,[[203, 554, 0, 0, 0], [292, 132, 462, 67, 0], [352, 9, 43, 125, 1], [425, 48, 10, 100, 1], [362, -62, 200, 13, 1], [352, -60, 44, 90, 1], [421, -47, 13, 5, 0], [423, -11, 22, 145, 1], [436, -13, 12, 3, 0], [446, 52, 0, 0, 0], [444, 52, 90, 15, 0], [498, 47, 11, 20, 1], [533, 49, 9, 18, 1], [542, 53, 130, 14, 0], [478, 5, 243, 10, 0], [479, -56, 17, 62, 1], [505, 46, 37, 21, 1], [510, 42, 24, 6, 0], [701, 11, 11, 106, 1], [441, 68, 229, 67, 1], [177, 547, 0, 0, 0], [714, -64, 39, 6, 1], [747, -57, 8, 189, 1], [748, -61, 7, 11, 1], [691, -4, 31, 16, 1], [691, -8, 30, 6, 0], [714, -60, 5, 7, 0], [652, -58, 39, 63, 1], [714, -69, 12, 5, 0], [726, -197, 21, 134, 1], [679, -124, 11, 3, 0], [637, -180, 41, 176, 1], [635, -183, 42, 3, 0], [560, -62, 43, 12, 1], [632, -92, 5, 31, 0], [593, -134, 2, 76, 0], [596, -68, 6, 8, 0], [495, -49, 157, 54, 2]])
    pygame.display.flip()
    clock.tick(60)

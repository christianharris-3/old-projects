import pygame,math
pygame.init()
screen = pygame.display.set_mode((700, 770))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class peice:
    def __init__(self,x,y,p,image,msq):
        self.x = x
        self.y = y
        self.p = p
        self.moved = False
        self.ability = False
        self.ability_used = False
        if self.p >0 and self.p<7:
            self.col = 'w'
            self.upgrading_images = [[pygame.image.load('whitepawn.png'),pygame.image.load('blackpawnrook1.png'),pygame.image.load('blackpawnrook2.png'),pygame.image.load('blackpawnrook3.png'),pygame.image.load('blackpawnrook4.png')],[pygame.image.load('whitepawn.png'),pygame.image.load('blackpawnknight1.png'),pygame.image.load('blackpawnknight2.png')],[pygame.image.load('whitepawn.png'),pygame.image.load('blackpawnbishop1.png'),pygame.image.load('blackpawnbishop2.png')],[pygame.image.load('whitepawn.png'),pygame.image.load('blackpawnqueen1.png'),]]
            for a in range(len(self.upgrading_images)):
                for b in range(len(self.upgrading_images[a])):
                    self.upgrading_images[a][b] = pygame.transform.scale(self.upgrading_images[a][b],(msq,msq))
                    self.upgrading_images[a][b].set_colorkey((127,127,127))
         
        elif self.p!= 0:
            self.col = 'b'
            self.upgrading_images = [[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnrook1.png'),pygame.image.load('blackpawnrook2.png'),pygame.image.load('blackpawnrook3.png'),pygame.image.load('blackpawnrook4.png')],[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnknight1.png'),pygame.image.load('blackpawnknight2.png')],[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnbishop1.png'),pygame.image.load('blackpawnbishop2.png')],[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnqueen1.png'),]]
            for a in range(len(self.upgrading_images)):
                for b in range(len(self.upgrading_images[a])):
                    self.upgrading_images[a][b] = pygame.transform.scale(self.upgrading_images[a][b],(msq,msq))
                    self.upgrading_images[a][b].set_colorkey((127,127,127))
        self.upgrade_stage = 0
        self.upgradin = False
        self.upgrade_to = 0
        self.check_images = []
        for a in range(20):
            check_image = pygame.Surface((msq,msq), pygame.SRCALPHA)
            pygame.draw.circle(check_image,(255,0,0,20+a*5),(msq/2,msq/2),msq*(0.5-(a/50)))
            self.check_images.append(check_image)
        self.image = pygame.transform.scale(image,(msq,msq))
        self.image.set_colorkey((127,127,127))
        if self.p == 1: self.direction,self.directions = 3,[[0,1],[1,0],[0,-1],[-1,0],[0,1],[1,0]]
        elif self.p == 7: self.direction,self.directions = 1,[[0,1],[1,0],[0,-1],[-1,0],[0,1],[1,0]]
        elif self.p == 11 or self.p == 12 or self.p == 5 or self.p == 6: self.directions = [[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]]
        elif self.p == 2 or self.p == 8: self.directions = [[0,1],[1,0],[0,-1],[-1,0]]
        elif self.p == 4 or self.p == 10: self.directions = [[1,1],[1,-1],[-1,-1],[-1,1]]
        elif self.p == 3 or self.p == 9: self.directions = [[1,2],[2,1],[2,-1],[1,-2],[-1,-2],[-2,-1],[-2,1],[-1,2]]
        if self.p >6:self.np = self.p-6
        else:self.np = self.p
        self.abis = ['nan','nan','FORTIFY','CHARGE','CLEANSE','DESTROY','RESIGN']
        self.enpassant = False
    def draw(self,w,x,y,sel,mpos,holding,check):
        if self.upgradin:
            if self.upgrade_stage == 0:
                self.image = self.upgrading_images[self.upgrade_to][0]
            else:
                self.image = self.upgrading_images[self.upgrade_to][self.upgrade_stage-1]
        if self.np == 6:
            if check[int(self.p/6)-1]:
                for a in self.check_images:
                    screen.blit(a,(self.x*w+x,self.y*w+y))
        if holding:
            if sel == [self.x,self.y]:
                self.image.set_alpha(100)
                screen.blit(self.image,(self.x*w+x,self.y*w+y))
                self.image.set_alpha(255)
                screen.blit(self.image,(mpos[0]-w/2,mpos[1]-w/2))
            else:
                screen.blit(self.image,(self.x*w+x,self.y*w+y))
        else:
            screen.blit(self.image,(self.x*w+x,self.y*w+y))
        if sel == [self.x,self.y]:
            if self.np != 1:
                if pygame.Rect(x+w*2,y+w*8.2,w*4,w*0.7).collidepoint(pygame.mouse.get_pos()):
                    pygame.draw.rect(screen,(140,140,140),pygame.Rect(x+w*2,y+w*8.2,w*4,w*0.7))
                    if pygame.mouse.get_pressed()[0] and not self.ability_used:
                        self.ability = True
                        self.ability_used = True
                else:
                    pygame.draw.rect(screen,(127,127,127),pygame.Rect(x+w*2,y+w*8.2,w*4,w*0.7))
                pygame.draw.rect(screen,(80,80,80),pygame.Rect(x+w*2,y+w*8.2,w*4,w*0.7),5)
                write(x+w*4,y+w*8.55,'USE '+self.abis[self.np],(200,200,200),int(w*0.5))
    def pos_moves(self,b,check):
        pospos = []
        if self.np == 1:
            if not self.moved and b[self.y+self.directions[self.direction][0]][self.x+self.directions[self.direction][1]] == 0 and b[self.y+self.directions[self.direction][0]*2][self.x+self.directions[self.direction][1]*2] == 0:pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0]*2,self.x+self.directions[self.direction][1]*2],['enpass']])
            if self.inside([self.y+self.directions[self.direction][0],self.x+self.directions[self.direction][1]]) and b[self.y+self.directions[self.direction][0]][self.x+self.directions[self.direction][1]] == 0: pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0],self.x+self.directions[self.direction][1]]])
            if self.inside([self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]]) and b[self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0]][self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]] != 0 and b[self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0]][self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]].col != self.col:
                    pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]]])
            if self.inside([self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]]) and b[self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0]][self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]] != 0 and b[self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0]][self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]].col != self.col: pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]]])
            if self.inside([self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]]) and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]] != 0 and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]].col != self.col and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]].enpassant: pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0]+self.directions[self.direction+1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction+1][1]],['enpassant']])
            if self.inside([self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]]) and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]] != 0 and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]].col != self.col and b[self.y][self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]].enpassant: pospos.append([[self.x,self.y],[self.y+self.directions[self.direction][0]+self.directions[self.direction-1][0],self.x+self.directions[self.direction][1]+self.directions[self.direction-1][1]],['enpassant']])
            if not self.moved and b[self.y+self.directions[self.direction+2][0]][self.x+self.directions[self.direction+2][1]] == 0 and self.x != 4 and not self.upgrading(self.col,b): pospos.append([[self.x,self.y],[self.y+self.directions[self.direction+2][0],self.x+self.directions[self.direction+2][1]]])
        elif self.np == 3 or self.np == 6:
            for a in self.directions:
                if self.inside([self.y+a[0],self.x+a[1]]) and (b[self.y+a[0]][self.x+a[1]] == 0 or b[self.y+a[0]][self.x+a[1]].col != self.col): pospos.append([[self.x,self.y],[self.y+a[0],self.x+a[1]]])
            if self.moved == False:
                rank = self.y
                if b[rank][0] != 0 and b[rank][0].np == 2 and b[rank][1] == 0 and b[rank][2] == 0 and b[rank][3] == 0:
                    pospos.append([[self.x,self.y],[self.y,self.x-2],['castle',[self.x-4,self.y],[self.x-1,self.y]]])
                if b[rank][7] != 0 and b[rank][7].np == 2 and b[rank][6] == 0 and b[rank][5] == 0:
                    pospos.append([[self.x,self.y],[self.y,self.x+2],['castle',[self.x+3,self.y],[self.x+1,self.y]]])
        elif self.np == 2 or self.np == 4 or self.np == 5:
            for a in self.directions:
                for d in range(1,9):
                    if self.inside([self.y+a[0]*d,self.x+a[1]*d]) and not (b[self.y+a[0]*d][self.x+a[1]*d] != 0 and b[self.y+a[0]*d][self.x+a[1]*d].col == self.col):
                        if b[self.y+a[0]*d][self.x+a[1]*d] == 0 or b[self.y+a[0]*d][self.x+a[1]*d].col != self.col:
                            pospos.append([[self.x,self.y],[self.y+a[0]*d,self.x+a[1]*d]])
                            if b[self.y+a[0]*d][self.x+a[1]*d]!=0 and b[self.y+a[0]*d][self.x+a[1]*d].col != self.col:
                                break      
                    else:
                        break
        if check:
            invalid = []
            for a in pospos:
                if self.makes_check(b,a):
                    invalid.append(a)
                a[1].reverse()
            for b in invalid:
                pospos.remove(b)
        pospos2 = []
        for a in pospos:
            pospos2.append(a[1])
        return pospos,pospos2
    def inside(self,cord):
        if cord[0]>-1 and cord[0]<8 and cord[1]>-1 and cord[1]<8:
            return True
        return False
    def check_check(self,check,b):
        king_c = []
        move_to = []
        for y in range(8):
            for x in range(8):
                if b[y][x] != 0 and (b[y][x].np == 6 and b[y][x].col == check):
                    king_c = [y,x]
                if b[y][x] != 0 and b[y][x].col != check:
                    nul,poses = b[y][x].pos_moves(b,False)
                    for c in poses:
                        move_to.append(c)
        if king_c != []:
            if king_c in move_to:
                return True
        return False
    def makes_check(self,b,move):
        move[1].reverse()
        nb = copy(b)
        nb[move[1][1]][move[1][0]] = nb[move[0][1]][move[0][0]]
        nb[move[0][1]][move[0][0]] = 0
        nb[move[1][1]][move[1][0]].x = move[1][1]
        nb[move[1][1]][move[1][0]].y = move[1][0]
        if self.check_check(self.col,nb):
            return True
        return False
    def col_of(self,i):
        if i>0 and i<7:
            return 'w'
        elif i!=0:
            return 'b'
    def upgrading(self,col,b):
        bla = False
        whi = False
        for x in range(8):
            if b[0][x] != 0 and b[0][x].p == 7:
                bla = True
            if b[7][x] != 0 and b[7][x].p == 1:
                whi = True
        if col == 'w':
            return whi
        else:
            return bla
                    
                
        
                    
        
class board:
    def __init__(self,mx,my,ms):
        self.mx = mx
        self.my = my
        self.ms = ms
        self.msq = int(ms/8)
        self.black_upgrading_images = [[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnrook1.png'),pygame.image.load('blackpawnrook2.png'),pygame.image.load('blackpawnrook3.png')],[pygame.image.load('blackpawn.png'),pygame.image.load('blackpawnknight1.png'),pygame.image.load('blackpawnknight1.png')],[],[]]
        self.images = [0,pygame.image.load('whitepawn.png'),pygame.image.load('whiterook.png'),pygame.image.load('whiteknight.png'),pygame.image.load('whitebishop.png'),pygame.image.load('whitequeen.png'),pygame.image.load('whiteking.png'),pygame.image.load('blackpawn.png'),pygame.image.load('blackrook.png'),pygame.image.load('blackknight.png'),pygame.image.load('blackbishop.png'),pygame.image.load('blackqueen.png'),pygame.image.load('blackking.png'),pygame.image.load('lightbacking.png'),pygame.image.load('darkbacking.png'),pygame.image.load('whitepawnprom.png'),pygame.image.load('blackpawnprom.png')]
        self.images[13] = pygame.transform.scale(self.images[13],(self.msq,self.msq))
        self.images[13].set_colorkey((127,127,127))
        self.images[14] = pygame.transform.scale(self.images[14],(self.msq,self.msq))
        self.images[14].set_colorkey((127,127,127))
        self.images[15] = pygame.transform.scale(self.images[15],(self.msq,self.msq*4))
        self.images[15].set_colorkey((127,127,127))
        self.images[16] = pygame.transform.scale(self.images[16],(self.msq,self.msq*4))
        self.images[16].set_colorkey((127,127,127))
        self.bor = [[0,0,10,0,12,0,9,0],
               [7,7,7,7,7,7,7,7],
               [0,0,0,0,0,0,0,0],
               [0,0,0,0,0,0,0,0],
               [0,0,0,0,0,0,0,0],
               [0,0,0,0,0,0,0,0],
               [1,1,1,1,1,1,1,1],
               [0,0,4,0,6,0,3,0]]
        self.b = []
        self.turn = 'w'
        self.pawnupgrade = [[5,3,3,9,4,3,3,5],[2,3,4,5,6,4,3,2],[0,1,2,3,6,2,1,0]]
        self.mbpos = 0
        self.kdown = False
        self.inhand = False
        self.pawnlevelw = []
        self.pawnlevelb = []
        self.selected = []
        self.selected_moves = []
        self.prev_move = []
        self.movenum = 1
        self.moveinc = False
        self.won = 'n'
        self.checks = [0,0]
        self.upgrading = 0
        for g in range(8):
            self.b.append([])
            for h in range(8):
                if self.bor[g][h] != 0: self.b[g].append(peice(h,g,self.bor[g][h],self.images[self.bor[g][h]],self.msq))
                else: self.b[g].append(0)
    def main(self):
        self.pawntransform()
        if self.upgrading == 0:
            self.get_mouse()
            self.draw()
        else:
            self.draw()
            self.promote_get()
    def draw(self):
        for y in range(8):
            for x in range(8):
                cols = [(240,217,181),(181,136,99),(130,151,105),(100,111,64),(205,210,106),(170,162,58)]
                if [x,y] == self.selected: increment =2
                elif [x,y] in self.prev_move: increment = 4
                else: increment = 0
                if (y+x)%2 ==0:
                    pygame.draw.rect(screen,cols[0+increment],pygame.Rect(self.mx+self.msq*x,self.my+self.msq*y,self.msq,self.msq))
                else:
                    pygame.draw.rect(screen,cols[1+increment],pygame.Rect(self.mx+self.msq*x,self.my+self.msq*y,self.msq,self.msq))
                if self.b[y][x] != 0:
                    self.b[y][x].draw(self.msq,self.mx,self.my,self.selected,pygame.mouse.get_pos(),self.inhand,self.checks)
        if self.mbpos!=0:
            pygame.draw.rect(screen,(150,150,150),pygame.Rect(self.mx+(self.mbpos[0]*self.msq),self.my+(self.mbpos[1]*self.msq),self.msq,self.msq),3)
        for a in self.selected_moves:
            if self.b[a[0]][a[1]] == 0:
                if (a[1]+a[0])%2 == 0: pygame.draw.circle(screen,(131,151,106),(self.mx+(self.msq*a[1])+self.msq/2,self.my+(self.msq*a[0])+self.msq/2),self.msq*0.15)
                else: pygame.draw.circle(screen,(100,111,64),(self.mx+(self.msq*a[1])+self.msq/2,self.my+(self.msq*a[0])+self.msq/2),self.msq*0.15)
            else:
                if (a[1]+a[0])%2 == 0: screen.blit(self.images[13],(self.mx+(self.msq*a[1]),self.my+(self.msq*a[0])))
                else: screen.blit(self.images[14],(self.mx+(self.msq*a[1]),self.my+(self.msq*a[0])))
        if self.selected != []:
            self.b[self.selected[1]][self.selected[0]].draw(self.msq,self.mx,self.my,self.selected,pygame.mouse.get_pos(),self.inhand,self.checks)
    def get_mouse(self):
        self.mpos = pygame.mouse.get_pos()
        self.mprs = pygame.mouse.get_pressed()
        if self.mpos[0]>self.mx and self.mpos[1]>self.my and self.mpos[0]<self.mx+self.ms-2 and self.mpos[1]<self.my+self.ms-2:
            self.mbpos = [int((self.mpos[0]-self.mx)/self.msq),int((self.mpos[1]-self.my)/self.msq)]
            if self.b[self.mbpos[1]][self.mbpos[0]]!=0 and self.mprs[0] and not self.kdown and self.b[self.mbpos[1]][self.mbpos[0]].col == self.turn:
                self.selected = self.mbpos
                self.selected_all,self.selected_moves = self.b[self.mbpos[1]][self.mbpos[0]].pos_moves(self.b,True)
                self.inhand = True
                self.kdown = True
            elif (not self.mprs[0] and self.kdown) and [self.mbpos[1],self.mbpos[0]] in self.selected_moves:
                self.move(self.selected,[self.mbpos[0],self.mbpos[1]],self.selected_all[self.selected_moves.index([self.mbpos[1],self.mbpos[0]])],True)
            elif (self.mprs[0] and not self.kdown) and [self.mbpos[1],self.mbpos[0]] in self.selected_moves:
                self.move(self.selected,[self.mbpos[0],self.mbpos[1]],self.selected_all[self.selected_moves.index([self.mbpos[1],self.mbpos[0]])],True)
            elif (self.mprs[0] and not self.kdown and self.b[self.mbpos[1]][self.mbpos[0]]==0 and not([self.mbpos[1],self.mbpos[0]] in self.selected_moves)) or ((not self.mprs[0] and self.kdown) and self.b[self.mbpos[1]][self.mbpos[0]]==0 and not([self.mbpos[1],self.mbpos[0]] in self.selected_moves)):
                self.selected = []
                self.selected_moves = []
                self.inhand = False
        if self.selected != [] and self.b[self.selected[1]][self.selected[0]]!=0 and self.b[self.selected[1]][self.selected[0]].ability:
            self.b[self.selected[1]][self.selected[0]].ability = False
            self.move(self.selected,[self.selected[0],self.selected[1]],[self.selected,[self.selected[0],self.selected[1]],self.b[self.selected[1]][self.selected[0]].abis[self.b[self.selected[1]][self.selected[0]].np]],True)
        else:
            self.mbpos = 0
        if not self.mprs[0]:
            self.kdown = False
            self.inhand = False
    def promote_get(self):
        self.mpos = pygame.mouse.get_pos()
        self.mprs = pygame.mouse.get_pressed()
        if self.mpos[0]>self. mx and self.mpos[1]>self.my and self.mpos[0]<self.mx+self.ms and self.mpos[1]<self.my+self.ms:
            self.mbpos = [int((self.mpos[0]-self.mx)/self.msq),int((self.mpos[1]-self.my)/self.msq)]
        if self.b[self.upgrading[0]][self.upgrading[1]].col == 'w':
            for a in range(4):
                if [int((self.upgrading[1]*self.msq+self.mx+(self.msq/2)-self.mx)/self.msq),int((self.upgrading[0]*self.msq+self.my+(self.msq/2)+self.msq*a-self.my)/self.msq)] == self.mbpos:
                    pygame.draw.circle(screen,(150,150,150),(self.upgrading[1]*self.msq+self.mx+(self.msq/2),self.upgrading[0]*self.msq+self.my+(self.msq/2)+self.msq*a),self.msq/2)
                    if self.mprs[0]:
                        ptemp = peice(self.b[self.upgrading[0]][self.upgrading[1]].x,self.b[self.upgrading[0]][self.upgrading[1]].y,(3-a)+2,self.images[(3-a)+2],self.msq)
                        self.b[self.upgrading[0]][self.upgrading[1]] = ptemp
                        self.upgrading = 0
                        self.mates_check()
                        return 0
                else:
                    pygame.draw.circle(screen,(100,100,100),(self.upgrading[1]*self.msq+self.mx+(self.msq/2),self.upgrading[0]*self.msq+self.my+(self.msq/2)+self.msq*a),self.msq/2)
            screen.blit(self.images[15],(self.upgrading[1]*self.msq+self.mx,self.upgrading[0]*self.msq+self.my))
        else:
            for a in range(4):
                if [int((self.upgrading[1]*self.msq+self.mx+(self.msq/2)-self.mx)/self.msq),int((self.upgrading[0]*self.msq+self.my-(self.msq*3)+(self.msq/2)+self.msq*a-self.my)/self.msq)] == self.mbpos:
                    pygame.draw.circle(screen,(150,150,150),(self.upgrading[1]*self.msq+self.mx+(self.msq/2),self.upgrading[0]*self.msq+self.my-(self.msq*3)+(self.msq/2)+self.msq*a),self.msq/2)
                    if self.mprs[0]:
                        ptemp = peice(self.b[self.upgrading[0]][self.upgrading[1]].x,self.b[self.upgrading[0]][self.upgrading[1]].y,a+8,self.images[a+8],self.msq)
                        self.b[self.upgrading[0]][self.upgrading[1]] = ptemp
                        self.upgrading = 0
                        self.mates_check()
                        return 0
                else:
                    pygame.draw.circle(screen,(100,100,100),(self.upgrading[1]*self.msq+self.mx+(self.msq/2),self.upgrading[0]*self.msq+self.my-(self.msq*3)+(self.msq/2)+self.msq*a),self.msq/2)
            screen.blit(self.images[16],(self.upgrading[1]*self.msq+self.mx,self.upgrading[0]*self.msq+self.my-(self.msq*3)))
    def move(self,posa,posb,hole,m):
        for y in self.b:
            for x in y:
                if x != 0:
                    x.enpassant = False
        if posa != posb:
            self.b[posb[1]][posb[0]] = self.b[posa[1]][posa[0]]
            self.b[posa[1]][posa[0]] = 0
            self.b[posb[1]][posb[0]].x = posb[0]
            self.b[posb[1]][posb[0]].y = posb[1]
            self.b[posb[1]][posb[0]].moved = True
        if self.b[posb[1]][posb[0]].np == 1 and ((posb[1] == 7 and self.b[posb[1]][posb[0]].col == 'b') or (posb[1] == 0 and self.b[posb[1]][posb[0]].col == 'w')):
            self.upgrading = [posb[1],posb[0]]
        if self.b[posb[1]][posb[0]].np == 1 and ((posb[1] == 0 and self.b[posb[1]][posb[0]].col == 'b') or (posb[1] == 7 and self.b[posb[1]][posb[0]].col == 'w')):
            if self.b[posb[1]][posb[0]].col == 'w':
                self.pawnlevelw = [[posb[1],posb[0]],self.pawnupgrade[0][posb[0]],self.pawnupgrade[1][posb[0]]]
                self.b[posb[1]][posb[0]].upgrade_to = self.pawnupgrade[2][posb[0]]
                self.b[posb[1]][posb[0]].upgradin = True
                self.b[posb[1]][posb[0]].upgrade_stage = 0
            else:
                self.pawnlevelb = [[posb[1],posb[0]],self.pawnupgrade[0][posb[0]],self.pawnupgrade[1][posb[0]]]
                self.b[posb[1]][posb[0]].upgrade_to = self.pawnupgrade[2][posb[0]]
                self.b[posb[1]][posb[0]].upgradin = True
                self.b[posb[1]][posb[0]].upgrade_stage = 0
        if m:
            if self.turn == 'w':
                self.turn = 'b'
                self.moveinc = True
            else:
                self.turn = 'w'
                self.movenum+=1
                self.moveinc = True
            self.selected = []
            self.selected_moves = []
            self.inhand = False
            self.prev_move = [posa,posb]
        if len(hole) == 3:
            if hole[2][0] == 'castle':
                self.move(hole[2][1],hole[2][2],[],False)
            elif hole[2][0] == 'enpass':
                self.b[posb[1]][posb[0]].enpassant = True
            elif hole[2][0] == 'enpassant':
                self.b[posa[1]][posb[0]] = 0
            elif hole[2] == 'FORTIFY':
                print('fortify')
            elif hole[2] == 'CHARGE':
                print('charge')
            elif hole[2] == 'CLEANSE':
                print('cleanse')
                dire = [[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]]
                for a in dire:
                    if self.b[posb[1]][posb[0]].inside([posb[1]+a[0],posb[0]+a[1]]) and self.b[posb[1]+a[0]][posb[0]+a[1]] != 0 and self.b[posb[1]+a[0]][posb[0]+a[1]].np == 1:
                        if self.b[posb[1]+a[0]][posb[0]+a[1]].p == 1:
                            self.b[posb[1]+a[0]][posb[0]+a[1]].p = 7
                            self.b[posb[1]+a[0]][posb[0]+a[1]].direction = 1
                            self.b[posb[1]+a[0]][posb[0]+a[1]].image = pygame.transform.scale(self.images[7],(self.msq,self.msq))
                            self.b[posb[1]+a[0]][posb[0]+a[1]].col = 'b'
                        else:
                            self.b[posb[1]+a[0]][posb[0]+a[1]].p = 1
                            self.b[posb[1]+a[0]][posb[0]+a[1]].direction = 3
                            self.b[posb[1]+a[0]][posb[0]+a[1]].image = pygame.transform.scale(self.images[1],(self.msq,self.msq))
                            self.b[posb[1]+a[0]][posb[0]+a[1]].col = 'w'
                        self.b[posb[1]+a[0]][posb[0]+a[1]].image.set_colorkey((127,127,127))
                        self.b[posb[1]+a[0]][posb[0]+a[1]].moved = True
                            
            elif hole[2] == 'DESTROY':
                print('destroy')
                dire = [[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]]
                for a in dire:
                    if self.b[posb[1]][posb[0]].inside([posb[1]+a[0],posb[0]+a[1]]) and self.b[posb[1]+a[0]][posb[0]+a[1]] != 0 and self.b[posb[1]+a[0]][posb[0]+a[1]].col != self.b[posb[1]][posb[0]].col:
                        self.b[posb[1]+a[0]][posb[0]+a[1]] = 0
            elif hole[2] == 'RESIGN':
                print('resign')
        self.mates_check()
    def check_check(self,check):
        king_c = []
        move_to = []
        for y in range(8):
            for x in range(8):
                if self.b[y][x] != 0 and self.b[y][x].np == 6 and self.b[y][x].col == check:
                    king_c = [y,x]
                if self.b[y][x] != 0 and self.b[y][x].col != check:
                    nul,poses = self.b[y][x].pos_moves(self.b,False)
                    for c in poses:
                        move_to.append(c)
        if king_c != []:
            if king_c in move_to:
                return True
        return False
    def mates_check(self):
        if self.checks[0] == 0 and self.check_check('w'):
            self.checks[0] = 1
            if self.check_check_mate('w'):
                print('WHITE IS MATED')
                self.won = 'b'
        elif not self.check_check('w'):
            self.checks[0] = 0
        if self.checks[1] == 0 and self.check_check('b'):
            self.checks[1] = 1
            if self.check_check_mate('b'):
                print('BLACK IS MATED')
                self.won = 'w'
        elif not self.check_check('b'):
            self.checks[1] = 0
        if self.won == 'n':
            white_moves = []
            black_moves = []
            if self.turn == 'w':
                stop = False
                for y in range(8):
                    for x in range(8):
                        if self.b[y][x] != 0 and self.b[y][x].col == 'w':
                            nul,ms = self.b[y][x].pos_moves(self.b,True)
                            for a in ms:
                                white_moves.append(a)
                                stop = True
                                break
                            if stop:
                                break
                    if stop:
                        break
            if self.turn == 'b':
                stop = False
                for y in range(8):
                    for x in range(8):
                        if self.b[y][x] != 0 and self.b[y][x].col == 'b':
                            nul,ms = self.b[y][x].pos_moves(self.b,True)
                            for a in ms:
                                black_moves.append(a)
                                stop = True
                                break
                            if stop:
                                break
                    if stop:
                        break
            if len(white_moves) == 0 and self.turn == 'w':
                print('WHITE IS STALE MATED, DRAW')
            if len(black_moves) == 0 and self.turn == 'b':
                print('BLACK IS STALE MATED, DRAW')
    def check_check_mate(self,mated):
        allm = []
        for y in range(8):
            for x in range(8):
                if self.b[y][x] != 0 and self.b[y][x].col == mated:
                    posm,nul = self.b[y][x].pos_moves(self.b,True)
                    for b in posm:
                        allm.append(b)
                    math_piece = [y,x]
        for a in allm:
            if not self.b[math_piece[0]][math_piece[1]].makes_check(self.b,a):
                return False
        return True
    def pawntransform(self):
        if self.moveinc:
            if self.pawnlevelw != [] and self.turn == 'w':
                self.pawnlevelw[1]-=1
                self.b[self.pawnlevelw[0][0]][self.pawnlevelw[0][1]].upgrade_stage+=1
                if self.pawnlevelw[1] == -1:
                    self.b[self.pawnlevelw[0][0]][self.pawnlevelw[0][1]] = peice(self.pawnlevelw[0][1],self.pawnlevelw[0][0],self.pawnlevelw[2],self.images[self.pawnlevelw[2]],self.msq)
                    self.b[self.pawnlevelw[0][0]][self.pawnlevelw[0][1]].upgrade_stage = 0
                    self.b[self.pawnlevelw[0][0]][self.pawnlevelw[0][1]].upgradin = False
                    self.pawnlevelw = []
            if self.pawnlevelb != [] and self.turn == 'b':
                self.pawnlevelb[1]-=1
                self.b[self.pawnlevelb[0][0]][self.pawnlevelb[0][1]].upgrade_stage+=1
                if self.pawnlevelb[1] == -1:
                    self.b[self.pawnlevelb[0][0]][self.pawnlevelb[0][1]] = peice(self.pawnlevelb[0][1],self.pawnlevelb[0][0],self.pawnlevelb[2]+6,self.images[self.pawnlevelb[2]+6],self.msq)
                    self.b[self.pawnlevelb[0][0]][self.pawnlevelb[0][1]].upgrade_stage = 0
                    self.b[self.pawnlevelb[0][0]][self.pawnlevelb[0][1]].upgradin = False
                    self.pawnlevelb = []
            self.moveinc = False
        
        
                
                
        
def copy(b):
    images = [0,pygame.image.load('whitepawn.png'),pygame.image.load('whiterook.png'),pygame.image.load('whiteknight.png'),pygame.image.load('whitebishop.png'),pygame.image.load('whitequeen.png'),pygame.image.load('whiteking.png'),pygame.image.load('blackpawn.png'),pygame.image.load('blackrook.png'),pygame.image.load('blackknight.png'),pygame.image.load('blackbishop.png'),pygame.image.load('blackqueen.png'),pygame.image.load('blackking.png'),pygame.image.load('lightbacking.png'),pygame.image.load('darkbacking.png')]
    nb = []
    for y in range(8):
        nb.append([])
        for x in range(8):
            if b[y][x] == 0:
                nb[y].append(0)
            else:
                nb[y].append(peice(x,y,b[y][x].p,images[b[y][x].p],10))
                nb[y][x].moved = b[y][x].moved
    return nb

aboard = board(20,20,650)
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True                
    screen.fill((100,100,100))
    aboard.main()
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
        

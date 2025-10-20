import pygame,random
pygame.init()

def d_bourd(screen,turn,array,selected):
    for x in range(len(array)):
        for y in range(len(array[x])):
            if (x+y)%2 == 0:
                pygame.draw.rect(screen,(255,255,255),pygame.Rect(x*(screen.get_width()/8),y*(screen.get_height()/8),screen.get_width()/8,screen.get_height()/8))
            else:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(x*(screen.get_width()/8),y*(screen.get_height()/8),screen.get_width()/8,screen.get_height()/8))
            if array[x][y] == 1:
                pygame.draw.rect(screen,(0,150,0),pygame.Rect(x*(screen.get_width()/8),y*(screen.get_height()/8),screen.get_width()/8,screen.get_height()/8),2)
            mpos = pygame.mouse.get_pos()
            pygame.draw.rect(screen,(0,0,100),pygame.Rect(round(mpos[0]/(screen.get_width()/8)-0.5)*(screen.get_width()/8),round(mpos[1]/(screen.get_height()/8)-0.5)*(screen.get_height()/8),screen.get_width()/8,screen.get_height()/8),4)
            if array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] != 0 and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].typ == turn and pygame.mouse.get_pressed()[0]:
                pygame.draw.rect(screen,(0,150,0),pygame.Rect(round(mpos[0]/(screen.get_width()/8)-0.5)*(screen.get_width()/8),round(mpos[1]/(screen.get_height()/8)-0.5)*(screen.get_height()/8),screen.get_width()/8,screen.get_height()/8),2)
    return selected

def select_new(button_pre,array,screen,turn):
    mpos = pygame.mouse.get_pos()
    if array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] != 0 and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].typ == turn and pygame.mouse.get_pressed()[0] and not button_pre:
        if array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].selected == False:
            for a in range(len(array)):
                for b in range(len(array[a])):
                    if array[a][b] != 0:
                        array[a][b].selected = False
                        array[a][b].move_to = [[0,0]]
            array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].selected = True
        else:
            array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].selected = False
            array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)].move_to = [[0,0]]
        selected = [round(mpos[0]/(screen.get_width()/8)-0.5),round(mpos[1]/(screen.get_height()/8)-0.5)]
        button_pre = True
    return button_pre

def stale_test(array):
    whites_can = False
    blacks_can = False
    for x in range(len(array)):
        for y in range(len(array[x])):
            if array[x][y] != 0:
                if array[x][y].typ == 'white':
                    if (x<7 and y<7 and array[x+1][y+1] == 0) or (x<7 and y>0 and array[x+1][y-1] == 0) or (x<6 and y<6 and array[x+2][y+2] == 0) or (x<6 and y>1 and array[x+2][y-2]) == 0:
                        whites_can = True
                else:
                    if (x>0 and y<7 and array[x-1][y+1] == 0) or (x>0 and y>0 and array[x-1][y-1] == 0) or (x>1 and y<6 and array[x-2][y+2] == 0) or (x>1 and y>1 and array[x-2][y-2]) == 0:
                        blacks_can = True
    if not whites_can or not blacks_can:
        return True
    else:
        return False

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()
def write(x,y,text,col,size):
    largeText = pygame.font.Font('freesansbold.ttf',size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
def win_screen(winner,screen):
    all_cols = [0,100,200,200,100,0]
    done = False
    clock = pygame.time.Clock()
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            elif event.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
        screen.fill((all_cols[0],all_cols[1],all_cols[2]))
        write(round(screen.get_width()/2),round(screen.get_height()/2),str(winner)+' Wins!!',(all_cols[3],all_cols[4],all_cols[5]),round(screen.get_width()/8))
        for a in range(len(all_cols)):
            all_cols[a]+=random.randint(-2,2)
            if all_cols[a]>255:
                all_cols[a] = 0
            elif all_cols[a]<0:
                all_cols[a] = 255
        pygame.display.update()
        clock.tick(1000)
    pygame.quit()
        
class white_player:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.typ = 'white'
        self.selected = False
        self.move_to = [[0,0]]
        self.king = False
    def draw(self,screen):
        pygame.draw.circle(screen,(255,255,255),(round(self.x*(screen.get_width()/8)+screen.get_width()/16),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/20))
        if self.selected == True:
            pygame.draw.circle(screen,(0,150,0),(round(self.x*(screen.get_width()/8)+screen.get_width()/16),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/50))
        if self.move_to != [[0,0]]:
            nx,ny = 0,0
            for a in self.move_to:
                nx+=a[0]
                ny+=a[1]
                pygame.draw.rect(screen,(0,150,0),pygame.Rect((self.x+nx)*screen.get_width()/8,(self.y+ny)*screen.get_height()/8,screen.get_width()/8,screen.get_height()/8),5)
        if self.king:
            pygame.draw.circle(screen,(0,0,255),(round(self.x*(screen.get_width()/8)+screen.get_width()/16)-round(screen.get_width()/600),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/20),round(screen.get_width()/150))

    def select(self,array,screen):
        if self.selected == True:
            mpos = pygame.mouse.get_pos()
            mprs = pygame.mouse.get_pressed()
            if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y-1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                self.move_to = ([[0,0],[1,-1]])
            elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                self.move_to = ([[0,0],[1,1]])
            if self.king:
                if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x-1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y-1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                    self.move_to = ([[0,0],[-1,-1]])
                elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x-1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                    self.move_to = ([[0,0],[-1,1]])
            nx = 0
            ny = 0
            for b in self.move_to:
                nx+=b[0]
                ny+=b[1]
            self.select_take(array,mpos,mprs,screen,nx,ny)
    def select_take(self,array,mpos,mprs,screen,nx,ny):
        if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx+2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny+2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx+1][self.y+ny+1] != 0 and array[self.x+nx+1][self.y+ny+1].typ == 'black' and mprs[0]:
            self.move_to.append([2,2])
        elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx+2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny-2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx+1][self.y+ny-1] != 0 and array[self.x+nx+1][self.y+ny-1].typ == 'black' and mprs[0]:
            self.move_to.append([2,-2])
        if self.king:
            if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx-2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny+2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx-1][self.y+ny+1] != 0 and array[self.x+nx-1][self.y+ny+1].typ == 'black' and mprs[0]:
                self.move_to.append([-2,2])
            elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx-2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny-2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx-1][self.y+ny-1] != 0 and array[self.x+nx-1][self.y+ny-1].typ == 'black' and mprs[0]:
                self.move_to.append([-2,-2])
                
    def move(self,array,turn):
        kprs = pygame.key.get_pressed()
        if self.selected and self.move_to != [[0,0]] and kprs[pygame.K_SPACE]:
            for a in self.move_to:
                if a[0]%2 == 0:
                    array[self.x+round(a[0]/2)][self.y+round(a[1]/2)] = 0
                array[self.x+a[0]][self.y+a[1]] = self
                array[self.x][self.y] = 0
                self.x+=a[0]
                self.y+=a[1]    
            self.move_to = [[0,0]]
            for a in range(len(array)):
                for b in range(len(array[a])):
                    if array[a][b] != 0:
                        array[a][b].selected = False
                        array[a][b].move_to = [[0,0]]
            if self.x == 7:
                self.king = True
            return array,'black'
        return array,turn

class black_player:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.typ = 'black'
        self.selected = False
        self.move_to = [[0,0]]
        self.king = False
    def draw(self,screen):
        pygame.draw.circle(screen,(200,50,50),(round(self.x*(screen.get_width()/8)+screen.get_width()/16),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/20))
        if self.selected == True:
            pygame.draw.circle(screen,(0,150,0),(round(self.x*(screen.get_width()/8)+screen.get_width()/16),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/50))
        if self.move_to != [[0,0]]:
            nx,ny = 0,0
            for a in self.move_to:
                nx+=a[0]
                ny+=a[1]
                pygame.draw.rect(screen,(0,150,0),pygame.Rect((self.x+nx)*screen.get_width()/8,(self.y+ny)*screen.get_height()/8,screen.get_width()/8,screen.get_height()/8),5)
        if self.king:
            pygame.draw.circle(screen,(0,0,255),(round(self.x*(screen.get_width()/8)+screen.get_width()/16)-round(screen.get_width()/600),round(self.y*(screen.get_height()/8)+screen.get_height()/16)),round(screen.get_height()/20),round(screen.get_width()/150))
    def select(self,array,screen):
        if self.selected == True:
            mpos = pygame.mouse.get_pos()
            mprs = pygame.mouse.get_pressed()
            if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x-1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y-1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                self.move_to = ([[0,0],[-1,-1]])
            elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x-1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and mprs[0]:
                self.move_to = ([[0,0],[-1,1]])
            if self.king:
                if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y-1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0:
                    self.move_to = ([[0,0],[1,-1]])
                elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+1 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+1) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0:
                    self.move_to = ([[0,0],[1,1]])
            nx = 0
            ny = 0
            for b in self.move_to:
                nx+=b[0]
                ny+=b[1]
            self.select_take(array,mpos,mprs,screen,nx,ny)
    def select_take(self,array,mpos,mprs,screen,nx,ny):
        if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx-2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny+2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx-1][self.y+ny+1] != 0 and array[self.x+nx-1][self.y+ny+1].typ == 'white':
            self.move_to.append([-2,2])
        elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx-2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny-2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx-1][self.y+ny-1] != 0 and array[self.x+nx-1][self.y+ny-1].typ == 'white':
            self.move_to.append([-2,-2])
        if self.king:
            if (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx+2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny+2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx+1][self.y+ny+1] != 0 and array[self.x+nx+1][self.y+ny+1].typ == 'white':
                self.move_to.append([2,2])
            elif (round(mpos[0]/(screen.get_width()/8)-0.5) == self.x+nx+2 and round(mpos[1]/(screen.get_height()/8)-0.5) == self.y+ny-2) and array[round(mpos[0]/(screen.get_width()/8)-0.5)][round(mpos[1]/(screen.get_height()/8)-0.5)] == 0 and array[self.x+nx+1][self.y+ny-1] != 0 and array[self.x+nx+1][self.y+ny-1].typ == 'white':
                self.move_to.append([2,-2])
    def move(self,array,turn):
        kprs = pygame.key.get_pressed()
        if self.selected and self.move_to != [[0,0]] and kprs[pygame.K_SPACE]:
            for a in self.move_to:
                if a[0]%2 == 0:
                    array[self.x+round(a[0]/2)][self.y+round(a[1]/2)] = 0
                array[self.x+a[0]][self.y+a[1]] = self
                array[self.x][self.y] = 0
                self.x+=a[0]
                self.y+=a[1]    
            self.move_to = [[0,0]]
            for a in range(len(array)):
                for b in range(len(array[a])):
                    if array[a][b] != 0:
                        array[a][b].selected = False
                        array[a][b].move_to = [[0,0]]
            if self.x == 0:
                self.king = True
            return array,'white'
        return array,turn


def make_players():
    array = []
    for x in range(8):
        array.append([])
        for y in range(8):
            if (x+y)%2:
                if x<3:
                    array[x].append(white_player(x,y))
                elif x>4:
                    array[x].append(black_player(x,y))
                else:
                    array[x].append(0)
            else:   
                array[x].append(0)
    return array

def main():
    screen = pygame.display.set_mode((750, 750),pygame.RESIZABLE)
    clock = pygame.time.Clock()
    done = False
    turn = 'white'
    array = make_players()
    selected = 'n'
    button_pre = False
    mxfps = 0
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            elif event.type == pygame.VIDEORESIZE:
                screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
        screen.fill((255,255,255))
        turn2 = turn
        selected = d_bourd(screen,turn,array,selected)
        for x in array:
            for y in x:
                if y != 0:
                    y.draw(screen)
                    y.select(array,screen)
                    if y.typ == turn:
                        array,turn = y.move(array,turn)
        button_pre = select_new(button_pre,array,screen,turn)
        if button_pre and not pygame.mouse.get_pressed()[0]:
            button_pre = False
        whites = 0
        blacks = 0
        for a in array:
            for b in a:
                if b != 0:
                    if b.typ == 'black':
                        blacks+=1
                    else:
                        whites+=1
        if blacks == 0:
            pygame.display.update()
            return 'White',screen
        elif whites == 0:
            pygame.display.update()
            return 'Black',screen
        if turn2 != turn:
            if stale_test(array):
                pygame.display.update()
                return 'Nobody',screen
        pygame.display.update()
        clock.tick(10000000000)
        if clock.get_fps()>mxfps:
            print(mxfps)
            mxfps = clock.get_fps()
winner,screen = main()
win_screen(winner,screen)

import pygame,random
pygame.init()
class Main:
    def __init__(s):
        s.screen = pygame.display.set_mode((1000,1000),pygame.RESIZABLE)
        s.done = False
        s.clock = pygame.time.Clock()
        s.button_pre = False
        s.make_bourd()
        s.images = [pygame.image.load('non.png').convert(),pygame.image.load('pawn_white.png').convert(),pygame.image.load('rook_white.png').convert(),pygame.image.load('bishop_white.png').convert(),pygame.image.load('knight_white.png').convert(),pygame.image.load('queen_white.png').convert(),pygame.image.load('king_white.png').convert(),pygame.image.load('pawn_black.png').convert(),pygame.image.load('rook_black.png').convert(),pygame.image.load('bishop_black.png').convert(),pygame.image.load('knight_black.png').convert(),pygame.image.load('queen_black.png').convert(),pygame.image.load('king_black.png').convert(),pygame.image.load('white_wins.png').convert(),pygame.image.load('black_wins.png').convert(),pygame.image.load('promotion_white.png').convert(),pygame.image.load('promotion_black.png').convert()]
        s.selected = []
        s.pospos = []
        s.turn = 'white'
        s.kings = [1,1]
        s.white_castling = [1,1,1]
        s.black_castling = [1,1,1]
        s.promotions = []
        s.castlemove = []
        for a in range(len(s.images)):
            s.images[a].set_colorkey((255,255,255))
        while not s.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    s.done = True
                elif event.type == pygame.VIDEORESIZE:
                    s.screen = pygame.display.set_mode((event.w,event.h),pygame.RESIZABLE)
                s.screen.fill((227,229,225))
                s.run_functions()
                pygame.display.flip()
            s.clock.tick()
            #print(s.clock.get_fps())
        pygame.quit()
    def run_functions(s):
        s.assign_mouse()
        s.draw_bourd()
        if s.kings[0]+s.kings[1]==2:
            if s.promotions == []:
                s.draw_curser_box()
                s.select_piece()
                s.button_pre_check()
                s.move_peice()
            else:
                if s.promotions[0] == 7:
                    s.white_promotion()
                else:
                    s.black_promotion()
        else:
            s.draw_winner_screen()
    def make_bourd(s):
        s.bourd = [[0 for x in range(8)] for y in range(4)]
        s.bourd.insert(0,[1,1,1,1,1,1,1,1])
        s.bourd.insert(0,[2,4,3,5,6,3,4,2])
        s.bourd.append([7,7,7,7,7,7,7,7])
        s.bourd.append([8,10,9,11,12,9,10,8])
    def draw_bourd(s):
        for x in range(len(s.bourd)):
            for y in range(len(s.bourd)):
                if (x+y)%2 == 1: pygame.draw.rect(s.screen,(227,229,225),pygame.Rect(x*(s.swidth/8),y*(s.sheight/8),s.swidth/8,s.sheight/8))
                else: pygame.draw.rect(s.screen,(126,117,123),pygame.Rect(x*(s.swidth/8),y*(s.sheight/8),s.swidth/8,s.sheight/8))
                if s.screen.get_width()<s.screen.get_height():
                    s.screen.blit(pygame.transform.scale(s.images[s.bourd[x][y]],(round(s.swidth/8),round(s.swidth/8))),(x*(s.swidth/8),y*(s.sheight/8)))
                else:
                    s.screen.blit(pygame.transform.scale(s.images[s.bourd[x][y]],(round(s.sheight/8),round(s.sheight/8))),(x*(s.swidth/8),y*(s.sheight/8)))           
    def select_piece(s):
        if s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)] != 0:
            if s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)]<7 and s.turn == 'white' and s.mprs[0] and not s.button_pre: temp_sel = True
            elif s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)]>6 and s.turn == 'black' and s.mprs[0] and not s.button_pre: temp_sel = True
            else: temp_sel = False
            if temp_sel:
                if [round(s.mpos[0]/(s.swidth/8)-0.5),round(s.mpos[1]/(s.sheight/8)-0.5)] == s.selected:
                    s.selected = []
                    s.pospos = []
                else:
                    s.selected = [round(s.mpos[0]/(s.swidth/8)-0.5),round(s.mpos[1]/(s.sheight/8)-0.5)]
                    s.gen_pos_moves()
    def draw_curser_box(s):
        if [round(s.mpos[0]/(s.swidth/8)-0.5),round(s.mpos[1]/(s.sheight/8)-0.5)] != s.selected:
            pygame.draw.rect(s.screen,(50,150,150),pygame.Rect(round(s.mpos[0]/(s.swidth/8)-0.5)*(s.swidth/8),round(s.mpos[1]/(s.sheight/8)-0.5)*(s.sheight/8),round(s.swidth/8),round(s.sheight/8)),3)
        if s.selected != []:
            pygame.draw.rect(s.screen,(30,150,30),pygame.Rect(s.selected[0]*(s.swidth/8),s.selected[1]*(s.sheight/8),s.swidth/8,s.sheight/8),3)
        if s.pospos != [] and True:
            for a in s.pospos:
                pygame.draw.rect(s.screen,(30,100,30),pygame.Rect(a[0]*(s.swidth/8),a[1]*(s.sheight/8),s.swidth/8,s.sheight/8),3)
    def draw_winner_screen(s):
        if s.kings[0] == 0:
            s.screen.blit(pygame.transform.scale(s.images[14],(s.swidth,round(s.swidth/9))),(0,(s.swidth/9)*4))
        elif s.kings[1] == 0:
            s.screen.blit(pygame.transform.scale(s.images[13],(s.swidth,round(s.swidth/9))),(0,(s.swidth/9)*4))
    def button_pre_check(s):
        if s.button_pre and not s.mprs[0]:
            s.button_pre = False
        elif s.mprs[0] and not s.button_pre:
            s.button_pre = True
    def assign_mouse(s):
        s.swidth = s.screen.get_width()
        s.sheight = s.screen.get_height()
        s.mpos = pygame.mouse.get_pos()
        if s.mpos[0]>s.swidth: s.mpos = [s.swidth-1,s.mpos[1]]
        if s.mpos[1]>s.sheight: s.mpos = [s.mpos[0],s.sheight-1]
        s.mprs = pygame.mouse.get_pressed()
        s.kprs = pygame.key.get_pressed()
    def win_detection(s):
        s.kings = [0,0]
        for y in s.bourd:
            for x in y:
                if x == 6: s.kings[0] = 1
                elif x == 12: s.kings[1] = 1
    def white_promotion(s):
        s.screen.blit(pygame.transform.scale(s.images[15],(round(s.swidth/2),round(s.swidth/8))),(round(s.swidth/4),round(s.sheight/2)-round(s.swidth/16)))
        for b in range(4):
            if pygame.Rect(round(s.swidth/4)+(round(s.swidth/8)*b),round(s.sheight/2)-round(s.swidth/16),round(s.swidth/8),round(s.swidth/8)).collidepoint(s.mpos):
                pygame.draw.rect(s.screen,(30,100,50),pygame.Rect(round(s.swidth/4)+(round(s.swidth/8)*b),round(s.sheight/2)-round(s.swidth/16),round(s.swidth/8),round(s.swidth/8)),4)
                if s.mprs[0]:
                    s.bourd[s.promotions[0]][s.promotions[1]] = 5-b
                    s.promotions = []
    def black_promotion(s):
        s.screen.blit(pygame.transform.scale(s.images[16],(round(s.swidth/2),round(s.swidth/8))),(round(s.swidth/4),round(s.sheight/2)-round(s.swidth/16)))
        for b in range(4):
            if pygame.Rect(round(s.swidth/4)+(round(s.swidth/8)*b),round(s.sheight/2)-round(s.swidth/16),round(s.swidth/8),round(s.swidth/8)).collidepoint(s.mpos):
                pygame.draw.rect(s.screen,(30,100,50),pygame.Rect(round(s.swidth/4)+(round(s.swidth/8)*b),round(s.sheight/2)-round(s.swidth/16),round(s.swidth/8),round(s.swidth/8)),4)
                if s.mprs[0]:
                    s.bourd[s.promotions[0]][s.promotions[1]] = 11-b
                    s.promotions = []
    def move_peice(s):
        if s.pospos != [] and s.selected != [] and [round(s.mpos[0]/(s.swidth/8)-0.5),round(s.mpos[1]/(s.sheight/8)-0.5)] in s.pospos and s.mprs[0]:
            s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)] = s.bourd[s.selected[0]][s.selected[1]]
            s.bourd[s.selected[0]][s.selected[1]] = 0
            if (s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)] == 7 and round(s.mpos[0]/(s.swidth/8)-0.5) == 0) or (s.bourd[round(s.mpos[0]/(s.swidth/8)-0.5)][round(s.mpos[1]/(s.sheight/8)-0.5)] == 1 and round(s.mpos[0]/(s.swidth/8)-0.5) == 7):
                s.promotions = [round(s.mpos[0]/(s.swidth/8)-0.5),round(s.mpos[1]/(s.sheight/8)-0.5)]
            if s.castlemove != []:
                print(s.castlemove)
                s.bourd[s.castlemove[1][0]][s.castlemove[1][1]] = s.bourd[s.castlemove[0][0]][s.castlemove[0][1]]
                s.bourd[s.castlemove[0][0]][s.castlemove[0][1]] = 0
                for x in range(len(s.bourd)):
                    for y in range(len(s.bourd[x])):
                        if s.castlemove[0][0] == 0:
                            if s.bourd[x][y]>6 and s.bourd[x][y] != 12 and random.randint(0,15) == 1:
                                s.bourd[x][y] = 0
            s.castling_check()
            s.selected = []
            s.pospos = []
            s.win_detection()
            if s.turn == 'white':
                s.turn = 'black'
            else:
                s.turn = 'white'
    def castling_check(s):
        if s.bourd[0][0] != 2: s.white_castling[0] = 0
        elif s.bourd[0][4] != 6: s.white_castling[1] = 0
        elif s.bourd[0][7] != 2: s.white_castling[2] = 0
        elif s.bourd[7][0] != 8: s.black_castling[0] = 0
        elif s.bourd[7][4] != 12: s.black_castling[1] = 0
        elif s.bourd[7][7] != 8: s.black_castling[2] = 0
    def gen_pos_moves(s):
        s.castlemove = []
        selecnum = s.bourd[s.selected[0]][s.selected[1]]
        s.pospos = []
        if s.selected != []:
            if selecnum == 1:
                if s.selected[0] == 1 and s.bourd[s.selected[0]+1][s.selected[1]] == 0 and s.bourd[s.selected[0]+2][s.selected[1]] == 0: s.pospos.append([s.selected[0]+2,s.selected[1]])
                if s.selected[0]<7 and s.bourd[s.selected[0]+1][s.selected[1]] == 0: s.pospos.append([s.selected[0]+1,s.selected[1]])
                if s.selected[0]<7 and s.selected[1]>0 and s.bourd[s.selected[0]+1][s.selected[1]-1] > 6: s.pospos.append([s.selected[0]+1,s.selected[1]-1])
                if s.selected[0]<7 and s.selected[1]<7 and s.bourd[s.selected[0]+1][s.selected[1]+1] > 6: s.pospos.append([s.selected[0]+1,s.selected[1]+1])
            elif selecnum == 7:
                if s.selected[0] == 6 and s.bourd[s.selected[0]-1][s.selected[1]] == 0 and s.bourd[s.selected[0]-2][s.selected[1]] == 0: s.pospos.append([s.selected[0]-2,s.selected[1]])
                if s.selected[0]>0 and s.bourd[s.selected[0]-1][s.selected[1]] == 0: s.pospos.append([s.selected[0]-1,s.selected[1]])
                if s.selected[0]>0 and s.selected[1]>0 and s.bourd[s.selected[0]-1][s.selected[1]-1] != 0 and s.bourd[s.selected[0]-1][s.selected[1]-1]<7: s.pospos.append([s.selected[0]-1,s.selected[1]-1])
                if s.selected[0]>0 and s.selected[1]<7 and s.bourd[s.selected[0]-1][s.selected[1]+1] != 0 and s.bourd[s.selected[0]-1][s.selected[1]+1]<7: s.pospos.append([s.selected[0]-1,s.selected[1]+1])
            if selecnum == 2 or selecnum == 3 or selecnum == 5 or selecnum == 8 or selecnum == 9 or selecnum == 11:
                if selecnum == 2 or selecnum == 8: directions = [[1,0],[0,1],[-1,0],[0,-1]]
                elif selecnum == 3 or selecnum == 9: directions = [[1,1],[-1,1],[-1,-1],[1,-1]]
                elif selecnum == 5 or selecnum == 11: directions = [[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]]
                for a in directions:
                    for b in range(1,10):
                        if s.selected[0]+b*a[0]>-1 and s.selected[0]+b*a[0]<8 and s.selected[1]+b*a[1]>-1 and s.selected[1]+b*a[1]<8:
                            if s.bourd[s.selected[0]+b*a[0]][s.selected[1]+b*a[1]] == 0:
                                s.pospos.append([s.selected[0]+b*a[0],s.selected[1]+b*a[1]])
                            elif (s.bourd[s.selected[0]+b*a[0]][s.selected[1]+b*a[1]] > 6 and (selecnum == 2 or selecnum == 3 or selecnum == 5)) or (s.bourd[s.selected[0]+b*a[0]][s.selected[1]+b*a[1]] < 7 and (selecnum == 8 or selecnum == 9 or selecnum == 11)):
                                s.pospos.append([s.selected[0]+b*a[0],s.selected[1]+b*a[1]])
                                break
                            else: break
                        else: break
            if selecnum == 4 or selecnum == 10 or selecnum == 6 or selecnum == 12:
                if selecnum == 4 or selecnum == 10: directions = [[2,1],[1,2],[-2,1],[1,-2],[2,-1],[-1,2],[-2,-1],[-1,-2]]
                else: directions = [[1,0],[0,1],[-1,0],[0,-1],[1,1],[-1,1],[-1,-1],[1,-1]]
                for b in directions:
                    if s.selected[0]+b[0]>-1 and s.selected[0]+b[0]<8 and s.selected[1]+b[1]>-1 and s.selected[1]+b[1]<8 and ((s.bourd[s.selected[0]+b[0]][s.selected[1]+b[1]]>6 and (selecnum == 4 or selecnum == 6)) or (s.bourd[s.selected[0]+b[0]][s.selected[1]+b[1]]<7 and s.bourd[s.selected[0]+b[0]][s.selected[1]+b[1]] != 0 and (selecnum == 10 or selecnum == 12)) or s.bourd[s.selected[0]+b[0]][s.selected[1]+b[1]] == 0):
                        s.pospos.append([s.selected[0]+b[0],s.selected[1]+b[1]])
            if selecnum == 6 and s.white_castling[1] == 1:
                if s.white_castling[0] == 1 and s.bourd[0][1] == 0 and s.bourd[0][2] == 0 and s.bourd[0][3] == 0:
                    s.pospos.append([0,2])
                    s.castlemove = [[0,0],[0,3]]
                if s.white_castling[2] == 1 and s.bourd[0][5] == 0 and s.bourd[0][6] == 0:
                    s.pospos.append([0,6])
                    s.castlemove = [[0,7],[0,5]]
            elif selecnum == 12 and s.black_castling[1] == 1:
                if s.black_castling[0] == 1 and s.bourd[7][1] == 0 and s.bourd[7][2] == 0 and s.bourd[7][3] == 0:
                    s.pospos.append([7,2])
                    s.castlemove = [[7,0],[7,3]]
                if s.black_castling[2] == 1 and s.bourd[7][5] == 0 and s.bourd[7][6] == 0:
                    s.pospos.append([7,6])
                    s.castlemove = [[7,7],[7,5]]
                    
                
Main()
        

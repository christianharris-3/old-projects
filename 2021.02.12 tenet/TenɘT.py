import pygame,math,copy

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface, textSurface.get_rect()

def write(x,y,text,col,size,screen):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf, TextRect = text_objects(text, largeText, col)
    TextRect.center = (x,y)
    screen.blit(TextSurf, TextRect)
    
class main:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 680))
        self.done = False
        self.clock = pygame.time.Clock()
        self.maze_data = [pygame.Rect(0,0,800,5),pygame.Rect(0,0,5,600),pygame.Rect(795,0,5,600),pygame.Rect(0,595,800,5),pygame.Rect(395,0,10,200),pygame.Rect(100,195,600,10),pygame.Rect(100,95,200,10),pygame.Rect(500,95,300,10),pygame.Rect(0,295,300,10),pygame.Rect(500,295,300,10),pygame.Rect(100,395,200,10),pygame.Rect(195,400,10,100),pygame.Rect(0,495,100,10),pygame.Rect(395,400,10,200),pygame.Rect(400,395,300,10),pygame.Rect(500,495,300,10),pygame.Rect(300,495,100,10)]
        self.time = 0
        self.m_player = player(750,550,[],False)
        self.players = []
        self.direction = 'f'
        while not self.done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 6:
                        if self.direction == 'f':
                            self.direction = 'b'
                        else:
                            self.direction = 'f'
                        self.players.append(player(self.m_player.data[-1][0],self.m_player.data[-1][1],copy.deepcopy(self.m_player.data),True))
                        temp = self.m_player.data[-1]
                        self.m_player.data.clear()
                        self.m_player.data.append(temp)
            self.draw()
            if self.direction == 'f': self.time+=1
            else: self.time-=1
            pygame.display.flip()
            #print(self.clock.get_fps())
            self.clock.tick(60)
        pygame.quit()
        
    def draw(self):
        if self.direction == 'f':
            self.screen.fill((255,255,255))
            for a in self.maze_data:
                pygame.draw.rect(self.screen,(0,0,0),a)
                write(400,640,str(self.time),(0,0,0),60,self.screen)
        else:
            self.screen.fill((0,0,0))
            for a in self.maze_data:
                pygame.draw.rect(self.screen,(255,255,255),a)
                write(400,640,str(self.time),(255,255,255),60,self.screen)
        for a in self.players:
            a.draw(self.time,self.screen,self.maze_data)
        self.m_player.draw(self.time,self.screen,self.maze_data)
        
class player:
    def __init__(self,x,y,data,replay):
        self.x = x
        self.y = y
        self.data = data
        self.speed = 5
        if data == []:
            self.data.append([x,y])
        self.replay = replay
    def draw(self,time,screen,level_data):
        if self.replay:
            try:
                if time>0 and time<len(self.data):
                    pygame.draw.circle(screen,(0,255,0),(self.data[time]),30)
            except:
                pass
        else:
            pres = pygame.key.get_pressed()
            if pres[pygame.K_w]:
                self.y = -self.speed
            elif pres[pygame.K_s]:
                self.y = self.speed
            else:
                self.y = 0
            if pres[pygame.K_a]:
                self.x = -self.speed
            elif pres[pygame.K_d]:
                self.x = self.speed
            else:
                self.x = 0
            self.collidex(level_data)
            self.collidey(level_data)
            self.data.append([self.data[-1][0]+self.x,self.data[-1][1]+self.y])
            pygame.draw.circle(screen,(0,200,0),self.data[-1],30)
    def collidex(self,level_data):
        col = pygame.Rect(self.data[-1][0]-30+self.x,self.data[-1][1]-30,60,60).collidelistall(level_data)
        if len(col)>0:self.x = 0
    def collidey(self,level_data):
        col = pygame.Rect(self.data[-1][0]-30,self.data[-1][1]-30+self.y,60,60).collidelistall(level_data)
        if len(col)>0:self.y = 0
                
            
        
main()    

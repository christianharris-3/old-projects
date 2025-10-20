import pygame,time,random,math
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()

def text_objects(text, font, col):
    textSurface = font.render(text, True, col)
    return textSurface

def write(text,col,size):
    largeText = pygame.font.SysFont("impact", size)
    TextSurf = text_objects(text, largeText, col)
    return TextSurf

class node:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.xs = 0
        self.ys = 0
        self.connections = [[],[],[],[]]
        self.momentum = [0,0]
    def calc_forces(self,sidespacing,diaspacing):
        forces = [0,0]
        for a in range(len(self.connections)):
            if a%2 == 0:
                spacing = sidespacing
            else:
                spacing = diaspacing
            if self.connections[a]!=[]:
                totalforce = math.sqrt(abs((self.connections[a][0]-self.x)*(self.connections[a][0]-self.x)+(self.connections[a][1]-self.y)*(self.connections[a][1]-self.y)))
                if totalforce>spacing:
                    #print(spacing,totalforce,self.connections[a],self.x,self.y)
                    perc = abs(self.connections[a][0]-self.x)/abs(abs(self.connections[a][0]-self.x)+abs(self.connections[a][1]-self.y))
                    if self.connections[a][1]<self.y:
                        forces[1] += (totalforce-spacing)*(1-perc)*-1
                    else:
                        forces[1] += (totalforce-spacing)*(1-perc)
                    if self.connections[a][0]<self.x:
                        forces[0] += (totalforce-spacing)*perc*-1
                    else:
                        forces[0] += (totalforce-spacing)*perc
                elif totalforce>0:
                    #print(spacing,totalforce,self.connections[a],self.x,self.y)
                    perc = abs(self.connections[a][0]-self.x)/abs(abs(self.connections[a][0]-self.x)+abs(self.connections[a][1]-self.y))
                    if self.connections[a][1]<self.y:
                        forces[1] += (spacing-totalforce)*(1-perc)
                    else:
                        forces[1] += (spacing-totalforce)*(1-perc)*-1
                    if self.connections[a][0]<self.x:
                        forces[0] += (spacing-totalforce)*perc
                    else:
                        forces[0] += (spacing-totalforce)*perc*-1
        self.xs = (forces[0]/(spacing/4))
        self.ys = (forces[1]/(spacing/4))
    def move(self,solids):
        self.momentum[1]+=0.1
        self.momentum[0]+=(self.xs/5)
        self.momentum[1]+=(self.ys/5)
        self.xs+=self.momentum[0]
        self.ys+=self.momentum[1]
        stop = False
        for b in range(10):
            self.x+=(self.xs/10)
            for a in solids:
                if a.collidepoint(self.x,self.y):
                    if self.xs>0:
                        self.x = a.left-0.01
                    else:
                        self.x = a.right+0.01
                    self.momentum[0] = 0
                    self.momentum[1] *= 0.9
                    stop = True
                    break
            if stop: break
        stop = False
        for b in range(10):
            self.y+=(self.ys/10)
            for a in solids:
                if a.collidepoint(self.x,self.y):
                    if self.ys>0:
                        self.y = a.top-0.01
                    else:
                        self.y = a.bottom+0.01
                    self.momentum[1] = 0
                    self.momentum[0] *= 0.9
                    stop = True
                    break
            if stop: break
        
        self.momentum[0]*=0.995
        self.momentum[1]*=0.995
    def draw(self):
        pygame.draw.circle(screen,(0,0,0),(self.x,self.y),3)
        if self.connections[3] != []:
            pygame.draw.line(screen,(0,0,255),(self.x,self.y),self.connections[3],1)
        if self.connections[4] != []:
            pygame.draw.line(screen,(0,0,255),(self.x,self.y),self.connections[4],1)
        if self.connections[5] != []:
            pygame.draw.line(screen,(0,0,255),(self.x,self.y),self.connections[5],1)
        if self.connections[6] != []:
            pygame.draw.line(screen,(0,0,255),(self.x,self.y),self.connections[6],1)
        if len(self.connections) == 9:
            pygame.draw.line(screen,(0,0,255),(self.x,self.y),self.connections[8],1)

class softbody:
    def __init__(self,x,y,size,width,height):
        self.x = x
        self.y = y
        self.size = size
        self.width = width
        self.height = height
        self.spacing = width/size
        self.spacingdi = math.sqrt(self.spacing*self.spacing*2)
        self.nodes = [[node(int(a*self.spacing)+x,int(b*self.spacing)+y) for a in range(size)] for b in range(size)]
        self.selnode = [-1,-1]
    def draw(self,solids):
        for a in self.nodes:
            for b in a:
                b.draw()
        for b in solids:
            pygame.draw.rect(screen,(0,200,0),b)
    def node_move(self,solids):
        #print('-------------------')
        for a in self.nodes:
            for b in a:
                b.calc_forces(self.spacing,self.spacingdi)
        for a in self.nodes:
            for b in a:
                b.move(solids)   
    def connections(self,clicked):
        mindistance = 10000000
        mpos = pygame.mouse.get_pos()
        for a in range(len(self.nodes)):
            for b in range(len(self.nodes[a])):
                if clicked == 1:
                    distance = math.sqrt(abs((self.nodes[a][b].x-mpos[0])**2+(self.nodes[a][b].y-mpos[1])**2))
                    if distance<mindistance:
                        mindistance = distance
                        self.selnode = [a,b]
                elif clicked == -1:
                    if len(self.nodes[self.selnode[0]][self.selnode[1]].connections)>8:
                        del self.nodes[self.selnode[0]][self.selnode[1]].connections[-1]
                        self.selnode = [-1,-1]
                self.nodes[a][b].connections = [[],[],[],[],[],[],[],[]]
                if a>0:
                    self.nodes[a][b].connections[0] = [self.nodes[a-1][b].x,self.nodes[a-1][b].y]
                if a<len(self.nodes[a])-1:
                    self.nodes[a][b].connections[4] = [self.nodes[a+1][b].x,self.nodes[a+1][b].y]
                if b>0:
                    self.nodes[a][b].connections[2] = [self.nodes[a][b-1].x,self.nodes[a][b-1].y]
                if b<len(self.nodes)-1:
                    self.nodes[a][b].connections[6] = [self.nodes[a][b+1].x,self.nodes[a][b+1].y]
                if a>0 and b>0:
                    self.nodes[a][b].connections[1] = [self.nodes[a-1][b-1].x,self.nodes[a-1][b-1].y]
                if a<len(self.nodes[a])-1 and b>0:
                    self.nodes[a][b].connections[3] = [self.nodes[a+1][b-1].x,self.nodes[a+1][b-1].y]
                if b<len(self.nodes)-1 and a<len(self.nodes[a])-1:
                    self.nodes[a][b].connections[5] = [self.nodes[a+1][b+1].x,self.nodes[a+1][b+1].y]
                if a>0 and b<len(self.nodes[b])-1:
                    self.nodes[a][b].connections[7] = [self.nodes[a-1][b+1].x,self.nodes[a-1][b+1].y]
        if self.selnode!=[-1,-1]:
            if len(self.nodes[self.selnode[0]][self.selnode[1]].connections) > 8:
                self.nodes[self.selnode[0]][self.selnode[1]].connections[-1] = mpos
            else:
                self.nodes[self.selnode[0]][self.selnode[1]].connections.append(mpos)
solids = [pygame.Rect(0,700,800,50),pygame.Rect(300,300,100,100)]
blob = softbody(500,000,5,200,200)
#blob2 = softbody(100,000,5,400,200)
clicked = 0
while not done:
    change = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicked = 1
            change = True
        if event.type == pygame.MOUSEBUTTONUP:
            clicked = -1
            change = True
    if not change:
        clicked = 0
    screen.fill((255,255,255))
    blob.connections(clicked)
    blob.node_move(solids)
    blob.draw(solids)
##    blob2.connections(clicked)
##    blob2.node_move(solids)
##    blob2.draw(solids)
    pygame.display.flip()
    clock.tick(60)
    clicked = 0

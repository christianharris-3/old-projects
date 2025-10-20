import pygame,math,random
pygame.init()
screen = pygame.display.set_mode((800, 800))
done = False
clock = pygame.time.Clock()

def draw(lis,items,nodes,path,start,target):
    scale = 10
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    screen.fill((255,255,255))
    for y in range(len(lis)):
        for x in range(len(lis[y])):
            if lis[y][x] != 0:
                pygame.draw.rect(screen,(0,0,0),pygame.Rect(x*scale,y*scale,scale,scale))
    for a in items:
        pygame.draw.rect(screen,(0,0,255),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    for a in nodes:
        pygame.draw.rect(screen,(255,0,0),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    pygame.draw.rect(screen,(100,0,50),pygame.Rect(start[0]*scale,start[1]*scale,scale,scale))
    pygame.draw.rect(screen,(0,100,0),pygame.Rect(target[0]*scale,target[1]*scale,scale,scale)) 
    if path != 'found':
        for a in path:
            pygame.draw.rect(screen,(0,255,0),pygame.Rect(a[0]*scale,a[1]*scale,scale,scale))
    else:
        pygame.draw.line(screen,(255,0,0),(0,0),(screen.get_width(),screen.get_height()),30)
    pygame.display.flip()
    clock.tick(10)
    
def gen_grid():
    width = 71
    height = 21
    scale = 10
    screen = pygame.display.set_mode((width*scale,height*scale))
    lis = []
    for y in range(height):
        lis.append([])
        for x in range(width):
            if (x == 0 or y == 0 or x == width-1 or y == height-1) or random.randint(0,10) == 0:
                lis[y].append(1)
            else:
                lis[y].append(0)
    return lis

def search(searched,nodes,lis,target):
    searchout = 0
    #print(nodes)
    val = nodes[0][3]
    for a in range(len(nodes)):
        if nodes[a][3]<val:
            val = nodes[a][3]
            searchout = a
    di = [[0,-1],[1,0],[0,1],[-1,0]]
    for i in range(4):
        if not([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1]] in searched) and lis[nodes[searchout][1]+di[i][1]][nodes[searchout][0]+di[i][0]] == 0:
            temp = nodes[searchout][2].copy()
            temp.append(di[i])
            nodes.append([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1],temp,(target[0]-(nodes[searchout][0]+di[i][0]))+(target[1]-(nodes[searchout][1]+di[i][1]))])
            searched.append([nodes[searchout][0]+di[i][0],nodes[searchout][1]+di[i][1]])
            if [nodes[-1][0],nodes[-1][1]] == target:
                return searched,nodes,temp
    del nodes[searchout]
    return searched,nodes,0

start = [1,1]  
target = [69,19]
lis = gen_grid()
searched = [[start[0],start[1],]]
nodes = [[start[0],start[1],[],100000]]
path = []
found = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    draw(lis,searched,nodes,path,start,target)
    if not found:
        if len(nodes)>0:
            searched,nodes,found = search(searched,nodes,lis,target)
        else:
            found = 'no path found'
        if found != 0:
            if found == 'no path found':
                print(found)
                path = 'found'
            else:
                path = [[start[0],start[1]]]
                for a in found:
                    path.append([path[-1][0]+a[0],path[-1][1]+a[1]])
            found = True
    pygame.display.flip()
    clock.tick(600)
pygame.quit()
